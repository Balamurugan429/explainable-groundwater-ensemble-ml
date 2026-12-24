"""Utility functions for the Groundwater Prediction Dashboard."""

import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from typing import Dict, List
import io
from datetime import datetime


def create_correlation_heatmap(df: pd.DataFrame, feature_cols: List[str]) -> go.Figure:
    """Create an interactive correlation heatmap for features.
    
    Args:
        df: DataFrame containing the features
        feature_cols: List of feature column names
      
    Returns:
        Plotly figure object
    """
    # Calculate correlation matrix
    corr_matrix = df[feature_cols + ['target_water_depth_mbgl']].corr()
    
    # Create heatmap
    fig = go.Figure(data=go.Heatmap(
        z=corr_matrix.values,
        x=corr_matrix.columns,
        y=corr_matrix.columns,
        colorscale='RdBu',
        zmid=0,
        text=corr_matrix.values,
        texttemplate='%{text:.2f}',
        textfont={"size": 10},
        colorbar=dict(title="Correlation")
    ))
    
    fig.update_layout(
        title='Feature Correlation Matrix',
        template='plotly_dark',
        height=500,
        xaxis={'side': 'bottom'},
        yaxis={'side': 'left'}
    )
    
    return fig


def create_seasonal_pattern_chart(df: pd.DataFrame, district: str) -> go.Figure:
    """Create seasonal pattern visualization for a specific district.
    
    Args:
        df: DataFrame with groundwater data
        district: Name of the district
        
    Returns:
        Plotly figure object
    """
    # Filter data for the district
    dist_df = df[df['district'] == district].sort_values(['year', 'season'])
    
    # Separate by season
    pre_monsoon = dist_df[dist_df['season'] == 'Pre-Monsoon (May)']
    post_monsoon = dist_df[dist_df['season'] == 'Post-Monsoon (Nov)']
    
    fig = go.Figure()
    
    # Add Pre-Monsoon trace
    fig.add_trace(go.Scatter(
        x=pre_monsoon['year'],
        y=pre_monsoon['target_water_depth_mbgl'],
        mode='lines+markers',
        name='Pre-Monsoon (May)',
        line=dict(color='#ff6b6b', width=3),
        marker=dict(size=8)
    ))
    
    # Add Post-Monsoon trace
    fig.add_trace(go.Scatter(
        x=post_monsoon['year'],
        y=post_monsoon['target_water_depth_mbgl'],
        mode='lines+markers',
        name='Post-Monsoon (Nov)',
        line=dict(color='#4ecdc4', width=3),
        marker=dict(size=8)
    ))
    
    fig.update_layout(
        title=f'Seasonal Water Depth Pattern: {district} District (2018-2026)',
        xaxis_title='Year',
        yaxis_title='Water Depth (m bgl)',
        template='plotly_dark',
        height=450,
        hovermode='x unified'
    )
    
    return fig


def create_time_series_decomposition(df: pd.DataFrame, district: str) -> go.Figure:
    """Create time-series decomposition showing trend, seasonal, and residual components.
    
    Args:
        df: DataFrame with groundwater data
        district: Name of the district
        
    Returns:
        Plotly figure object with subplots
    """
    # Filter and prepare data
    dist_df = df[df['district'] == district].sort_values(['year', 'season']).copy()
    dist_df['period'] = dist_df['year'].astype(str) + '-' + dist_df['season'].str.split(' ').str[0]
    
    # Calculate trend using moving average
    dist_df['trend'] = dist_df['target_water_depth_mbgl'].rolling(window=3, center=True).mean()
    
    # Calculate seasonal component (deviation from trend)
    dist_df['seasonal'] = dist_df['target_water_depth_mbgl'] - dist_df['trend']
    
    # Calculate residuals
    dist_df['residual'] = dist_df['seasonal'] - dist_df['seasonal'].rolling(window=2, center=True).mean()
    
    # Create subplots
    fig = make_subplots(
        rows=3, cols=1,
        subplot_titles=('Original Time Series', 'Trend Component', 'Seasonal Component'),
        vertical_spacing=0.1
    )
    
    # Original series
    fig.add_trace(
        go.Scatter(x=dist_df.index, y=dist_df['target_water_depth_mbgl'], 
                   mode='lines+markers', name='Original', line=dict(color='#00b4d8')),
        row=1, col=1
    )
    
    # Trend
    fig.add_trace(
        go.Scatter(x=dist_df.index, y=dist_df['trend'], 
                   mode='lines', name='Trend', line=dict(color='#ff6b6b', width=3)),
        row=2, col=1
    )
    
    # Seasonal
    fig.add_trace(
        go.Bar(x=dist_df.index, y=dist_df['seasonal'], 
               name='Seasonal', marker_color='#4ecdc4'),
        row=3, col=1
    )
    
    fig.update_layout(
        title_text=f'Time-Series Decomposition: {district} District',
        template='plotly_dark',
        height=800,
        showlegend=True
    )
    
    fig.update_yaxes(title_text='Depth (m bgl)', row=1, col=1)
    fig.update_yaxes(title_text='Trend (m bgl)', row=2, col=1)
    fig.update_yaxes(title_text='Seasonal Effect', row=3, col=1)
    
    return fig


def create_extraction_vs_depth_scatter(df: pd.DataFrame) -> go.Figure:
    """Create scatter plot showing relationship between extraction and depth.
    
    Args:
        df: DataFrame with groundwater data
        
    Returns:
        Plotly figure object
    """
    fig = px.scatter(
        df,
        x='stage_of_extraction_pct',
        y='target_water_depth_mbgl',
        color='criticality_status',
        size='annual_rainfall_mm',
        hover_data=['district', 'year'],
        color_discrete_map={
            'Safe': '#2e7d32',
            'Semi-Critical': '#ed6c02',
            'Critical': '#d32f2f'
        },
        labels={
            'stage_of_extraction_pct': 'Stage of Extraction (%)',
            'target_water_depth_mbgl': 'Water Depth (m bgl)',
            'criticality_status': 'Status'
        },
        title='Extraction Rate vs Water Depth Analysis'
    )
    
    fig.update_layout(
        template='plotly_dark',
        height=500
    )
    
    return fig


def create_district_comparison_chart(df: pd.DataFrame, districts: List[str], year: int) -> go.Figure:
    """Create comparison chart for multiple districts.
    
    Args:
        df: DataFrame with groundwater data
        districts: List of district names to compare
        year: Year to compare
        
    Returns:
        Plotly figure object
    """
    # Filter data
    comparison_df = df[(df['district'].isin(districts)) & (df['year'] == year)]
    comparison_df = comparison_df.groupby('district').agg({
        'target_water_depth_mbgl': 'mean',
        'stage_of_extraction_pct': 'mean',
        'annual_rainfall_mm': 'mean',
        'criticality_status': 'first'
    }).reset_index()
    
    # Create subplots
    fig = make_subplots(
        rows=1, cols=3,
        subplot_titles=('Water Depth (m bgl)', 'Extraction Rate (%)', 'Annual Rainfall (mm)'),
        specs=[[{'type': 'bar'}, {'type': 'bar'}, {'type': 'bar'}]]
    )
    
    # Add traces
    fig.add_trace(
        go.Bar(x=comparison_df['district'], y=comparison_df['target_water_depth_mbgl'],
               marker_color='#00b4d8', name='Depth'),
        row=1, col=1
    )
    
    fig.add_trace(
        go.Bar(x=comparison_df['district'], y=comparison_df['stage_of_extraction_pct'],
               marker_color='#ff6b6b', name='Extraction'),
        row=1, col=2
    )
    
    fig.add_trace(
        go.Bar(x=comparison_df['district'], y=comparison_df['annual_rainfall_mm'],
               marker_color='#4ecdc4', name='Rainfall'),
        row=1, col=3
    )
    
    fig.update_layout(
        title_text=f'District Comparison for {year}',
        template='plotly_dark',
        height=400,
        showlegend=False
    )
    
    return fig


def create_multi_district_seasonal_comparison(df: pd.DataFrame, districts: List[str]) -> go.Figure:
    """Create comparison of seasonal patterns across multiple districts.
    
    Args:
        df: DataFrame with groundwater data
        districts: List of district names to compare
        
    Returns:
        Plotly figure object
    """
    fig = go.Figure()
    
    colors = ['#00b4d8', '#ff6b6b', '#4ecdc4', '#ffd60a', '#9d4edd']
    
    for idx, district in enumerate(districts[:5]):  # Limit to 5 districts
        dist_df = df[df['district'] == district].sort_values(['year', 'season'])
        
        fig.add_trace(go.Scatter(
            x=dist_df['year'],
            y=dist_df['target_water_depth_mbgl'],
            mode='lines+markers',
         name=district,
            line=dict(color=colors[idx % len(colors)], width=2),
            marker=dict(size=6)
        ))
    
    fig.update_layout(
        title='Multi-District Groundwater Depth Comparison (2018-2026)',
        xaxis_title='Year',
        yaxis_title='Water Depth (m bgl)',
        template='plotly_dark',
        height=500,
        hovermode='x unified',
        legend=dict(orientation='h', yanchor='bottom', y=1.02, xanchor='right', x=1)
    )
    
    return fig


def generate_prediction_report(prediction: Dict, district: str, params: Dict) -> str:
    """Generate a text report for prediction results.
    
    Args:
        prediction: Prediction results dictionary
        district: District name
        params: Input parameters dictionary
        
    Returns:
        Formatted report string
    """
    report = f"""
╔═══════════════════════════════════════════════════════════════╗
║   GROUNDWATER PREDICTION REPORT - {district.upper()}                      
╚══════════════════════════════════════════════════════════════════════════╝

Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
INPUT PARAMETERS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  • Stage of Extraction:        {params['stage_of_ext']:.2f}%
  • Rainfall Deficit:            {params['rain_def']:.2f}%
  • Multi-Year Trend Slope:      {params['trend_slope']:.3f} m/yr
  • Previous Year Depth:         {params['prev_depth']:.2f} m bgl
  • Annual Rainfall:             {params['annual_rain']:.0f} mm

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PREDICTION RESULTS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  🔮 Predicted Water Depth:     {prediction['predicted_depth_mbgl']} m bgl ({prediction['predicted_depth_mbgl']*3.28084:.1f} feet)
  
  🎯 Model Predictions:
     • Random Forest:            {prediction['rf_depth_mbgl']} m bgl
     • XGBoost:                  {prediction['xgb_depth_mbgl']} m bgl
     • Ensemble (Proposed):      {prediction['predicted_depth_mbgl']} m bgl
  
  🛡️ CGWB Criticality Status:  {prediction['criticality_status']}
  📊 Model Confidence:          {prediction.get('confidence_score', 0.95)*100:.1f}%

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
SHAP FEATURE ATTRIBUTIONS (Impact on Prediction)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""
    
    for feat, shap_val in prediction['shap_attributions'].items():
        impact = "↑ Increases depth" if shap_val > 0 else "↓ Decreases depth"
        report += f"  • {feat:30s}: {shap_val:+.4f}  {impact}\n"
    
    # Recommendations based on status
    report += "\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
    report += "RECOMMENDATIONS\n"
    report += "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
    
    if prediction['criticality_status'] == 'Critical':
        report += """
  ⚠️  IMMEDIATE ACTION REQUIRED:
     1. Implement artificial recharge structures (percolation tanks, recharge shafts)
     2. Regulate and monitor groundwater extraction permits
     3. Promote water-efficient irrigation (drip/sprinkler systems)
     4. Enforce mandatory rainwater harvesting in urban areas
"""
    elif prediction['criticality_status'] == 'Semi-Critical':
        report += """
  ⚠️  PROACTIVE MEASURES RECOMMENDED:
     1. Construct check dams along seasonal streams
     2. Expand rainwater harvesting infrastructure
     3. Monitor extraction rates closely
     4. Promote community awareness on water conservation
"""
    else:
        report += """
  ✅ MAINTAIN SUSTAINABLE PRACTICES:
     1. Continue bi-annual monitoring of groundwater levels
     2. Preserve existing recharge structures
     3. Promote community-based water management
     4. Document best practices for other districts
"""
    
    report += "\n" + "═" * 76 + "\n"
    report += "Report generated by: Groundwater ML Prediction System v2.0\n"
    report += "© 2026 Saveetha Engineering College - CSE Department\n"
    report += "═" * 76 + "\n"
    
    return report


def export_predictions_to_csv(predictions_df: pd.DataFrame) -> bytes:
    """Export predictions DataFrame to CSV bytes.
    
    Args:
        predictions_df: DataFrame with prediction results
        
    Returns:
        CSV data as bytes
    """
    buffer = io.StringIO()
    predictions_df.to_csv(buffer, index=False)
    return buffer.getvalue().encode()


def export_prediction_summary_csv(predictions: List[Dict], filename: str = 'predictions_summary.csv') -> bytes:
    """Export multiple predictions to CSV format.
    
    Args:
        predictions: List of prediction dictionaries
        filename: Output filename
        
    Returns:
        CSV data as bytes
    """
    # Flatten SHAP attributions
    export_data = []
    for pred in predictions:
        flat_pred = {
            'predicted_depth_mbgl': pred['predicted_depth_mbgl'],
            'rf_depth_mbgl': pred['rf_depth_mbgl'],
            'xgb_depth_mbgl': pred['xgb_depth_mbgl'],
            'criticality_status': pred['criticality_status'],
          'confidence_score': pred.get('confidence_score', 0.95)
        }
        # Add SHAP values
        for feat, val in pred['shap_attributions'].items():
            flat_pred[f'shap_{feat}'] = val
        export_data.append(flat_pred)
    
    export_df = pd.DataFrame(export_data)
    buffer = io.StringIO()
    export_df.to_csv(buffer, index=False)
    return buffer.getvalue().encode()


def calculate_district_risk_score(stage_ext: float, depth: float, rainfall_deficit: float) -> float:
    """Calculate composite risk score for a district.
    
    Args:
        stage_ext: Stage of extraction percentage
        depth: Water depth in meters
        rainfall_deficit: Rainfall deficit percentage
        
    Returns:
        Risk score between 0 (safe) and 100 (critical)
    """
    # Normalize components to 0-100 scale
    ext_score = min(100, (stage_ext / 180.0) * 100)  # Max extraction 180%
    depth_score = min(100, (depth / 40.0) * 100)     # Max depth 40m
    deficit_score = min(100, max(0, (rainfall_deficit / 60.0) * 100))  # Max deficit 60%
    
    # Weighted average (extraction is most critical)
    risk_score = (0.5 * ext_score + 0.3 * depth_score + 0.2 * deficit_score)
    
    return round(risk_score, 2)


def get_risk_color(risk_score: float) -> str:
    """Get color code based on risk score.
    
    Args:
        risk_score: Risk score between 0-100
        
    Returns:
        Hex color code
    """
    if risk_score < 40:
        return '#2e7d32'  # Green - Safe
    elif risk_score < 70:
        return '#ed6c02'  # Orange - Semi-Critical
    else:
        return '#d32f2f'  # Red - Critical
