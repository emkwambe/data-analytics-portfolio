"""
Financial Literacy-Debt Nexus Dashboard
========================================
Interactive Streamlit dashboard demonstrating the analysis layout.
PLACEHOLDER VALUES: the committed knowledge_gap_analysis.csv holds hard-coded
placeholder values, not survey responses and not the output of complete_analysis.py.

Run with: streamlit run dashboard.py

Dependencies:
    pip install streamlit pandas plotly

Author: Eddy Mkwambe
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# Page config
st.set_page_config(
    page_title="Financial Literacy-Debt Nexus",
    page_icon="📊",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: 700;
        color: #1a365d;
        margin-bottom: 0;
    }
    .sub-header {
        font-size: 1.1rem;
        color: #718096;
        margin-top: 0;
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 20px;
        border-radius: 10px;
        color: white;
    }
    .insight-box {
        background: #f7fafc;
        border-left: 4px solid #2b6cb0;
        padding: 15px;
        margin: 10px 0;
    }
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    """Load chart values (the committed file holds placeholders, not analysis output)."""
    try:
        gap_results = pd.read_csv('knowledge_gap_analysis.csv')
        return gap_results
    except FileNotFoundError:
        # Hard-coded placeholder values, not analysis output
        gap_results = pd.DataFrame({
            'Knowledge Area': ['Compound Interest', 'Inflation', 'Bond Prices', 
                              'Mortgage Terms', 'Risk Diversification', 'Stock Knowledge', 'Numeracy'],
            'Variable': ['M6', 'M7', 'M8', 'M9', 'M10', 'M31', 'M4'],
            '% Correct': [34, 58, 28, 75, 52, 48, 83],
            'Distress Rate (Wrong)': [42, 38, 40, 35, 39, 37, 32],
            'Distress Rate (Right)': [24, 28, 26, 29, 27, 28, 30],
            'Risk Ratio': [1.75, 1.36, 1.54, 1.21, 1.44, 1.32, 1.07]
        })
        return gap_results.sort_values('Risk Ratio', ascending=False)

def main():
    # Header
    st.markdown('<p class="main-header">📊 Financial Literacy-Debt Nexus</p>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Comparing knowledge gaps and debt distress: a layout demonstration using placeholder values, not analysis output or survey results</p>', unsafe_allow_html=True)
    st.markdown("---")
    
    # Load data
    df = load_data()
    
    # Key Metrics Row
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        top_gap = df.iloc[0]['Knowledge Area']
        st.metric("🎯 Highest Risk Ratio Gap (placeholder)", top_gap)
    
    with col2:
        top_ratio = df.iloc[0]['Risk Ratio']
        st.metric("⚠️ Max Risk Ratio (placeholder)", f"{top_ratio:.2f}x")
    
    with col3:
        avg_correct = df['% Correct'].mean()
        st.metric("📚 Avg Knowledge Score (placeholder)", f"{avg_correct:.0f}%")
    
    with col4:
        lowest_accuracy = df['% Correct'].min()
        st.metric("🔴 Lowest Accuracy (placeholder)", f"{lowest_accuracy:.0f}%")
    
    st.markdown("---")
    
    # Main visualization area
    tab1, tab2, tab3, tab4 = st.tabs(["🎯 Risk Impact", "📊 Knowledge Gaps", "🗺️ Priority Matrix", "📋 Data Table"])
    
    with tab1:
        st.subheader("Knowledge Gaps and Debt Distress (Placeholder Values)")
        st.markdown("*Distress rate for wrong answers divided by the rate for right answers (placeholder values)*")
        
        fig = px.bar(
            df.sort_values('Risk Ratio', ascending=True),
            y='Knowledge Area',
            x='Risk Ratio',
            orientation='h',
            color='Risk Ratio',
            color_continuous_scale='RdYlGn_r',
            text='Risk Ratio'
        )
        fig.update_traces(texttemplate='%{text:.2f}x', textposition='outside')
        fig.add_vline(x=1.0, line_dash="dash", line_color="gray", 
                      annotation_text="No difference")
        fig.update_layout(
            height=400,
            xaxis_title="Risk Ratio (Distress Rate Wrong ÷ Right)",
            yaxis_title="",
            showlegend=False
        )
        st.plotly_chart(fig, use_container_width=True)
        
        st.markdown("""
        <div class="insight-box">
        <strong>💡 How to read this:</strong> In the placeholder values, the distress rate for wrong
        Compound Interest answers is 1.75x the rate for right answers. This is not an analysis
        result or an observed finding, and does not support a recommendation.
        </div>
        """, unsafe_allow_html=True)
    
    with tab2:
        st.subheader("Knowledge Questions (Placeholder Values)")
        
        col1, col2 = st.columns(2)
        
        with col1:
            fig = px.bar(
                df.sort_values('% Correct', ascending=True),
                y='Knowledge Area',
                x='% Correct',
                orientation='h',
                color='% Correct',
                color_continuous_scale='RdYlGn',
                text='% Correct'
            )
            fig.update_traces(texttemplate='%{text:.0f}%', textposition='outside')
            fig.add_vline(x=50, line_dash="dash", line_color="gray")
            fig.update_layout(
                height=400,
                xaxis_title="% Answering Correctly",
                yaxis_title="",
                showlegend=False
            )
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Comparison chart: distress rates
            fig = go.Figure()
            
            fig.add_trace(go.Bar(
                name='Answered Wrong',
                y=df['Knowledge Area'],
                x=df['Distress Rate (Wrong)'],
                orientation='h',
                marker_color='#e53e3e'
            ))
            
            fig.add_trace(go.Bar(
                name='Answered Right',
                y=df['Knowledge Area'],
                x=df['Distress Rate (Right)'],
                orientation='h',
                marker_color='#38a169'
            ))
            
            fig.update_layout(
                barmode='group',
                height=400,
                xaxis_title="Debt Distress Rate (%)",
                yaxis_title="",
                legend=dict(orientation="h", yanchor="bottom", y=1.02)
            )
            st.plotly_chart(fig, use_container_width=True)
    
    with tab3:
        st.subheader("Intervention Priority Matrix (Placeholder Values)")
        st.markdown("*How gaps could be ranked, using placeholder values*")
        
        df['Gap Size'] = 100 - df['% Correct']
        
        fig = px.scatter(
            df,
            x='Gap Size',
            y='Risk Ratio',
            size=[100]*len(df),
            color='Risk Ratio',
            color_continuous_scale='RdYlGn_r',
            hover_name='Knowledge Area',
            text='Knowledge Area'
        )
        
        fig.update_traces(textposition='top center')
        
        # Add quadrant lines
        fig.add_hline(y=df['Risk Ratio'].median(), line_dash="dash", line_color="gray", opacity=0.5)
        fig.add_vline(x=df['Gap Size'].median(), line_dash="dash", line_color="gray", opacity=0.5)
        
        fig.update_layout(
            height=500,
            xaxis_title="Knowledge Gap Size (% answering incorrectly)",
            yaxis_title="Impact on Debt Distress (Risk Ratio)"
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        # Priority recommendations
        st.markdown("### 🎯 Example Ranking (Placeholder Values)")
        
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("**HIGH PRIORITY** (Large gap + High impact)")
            high_priority = df[(df['Gap Size'] > df['Gap Size'].median()) & 
                              (df['Risk Ratio'] > df['Risk Ratio'].median())]
            for _, row in high_priority.iterrows():
                st.markdown(f"- 🔴 **{row['Knowledge Area']}**")
        
        with col2:
            st.markdown("**MONITOR** (Small gap but high impact)")
            monitor = df[(df['Gap Size'] <= df['Gap Size'].median()) & 
                        (df['Risk Ratio'] > df['Risk Ratio'].median())]
            for _, row in monitor.iterrows():
                st.markdown(f"- 🟡 **{row['Knowledge Area']}**")
    
    with tab4:
        st.subheader("Placeholder Data")
        st.dataframe(df, use_container_width=True)
        
        csv = df.to_csv(index=False)
        st.download_button(
            label="📥 Download Placeholder CSV",
            data=csv,
            file_name="financial_literacy_placeholder_values.csv",
            mime="text/csv"
        )
    
    # Footer
    st.markdown("---")
    st.markdown("""
    **Data:** Hard-coded placeholder values, not analysis output. The FINRA National Financial Capability Study 2024 is a design reference; no survey responses are used.

    **Analysis:** Eddy Mkwambe | [LinkedIn](#) | [GitHub](#)
    
    *This dashboard demonstrates how to compare financial knowledge gaps with debt distress.
    It does not report findings about generated records or real people.*
    """)

if __name__ == "__main__":
    main()
