import streamlit as st
import pandas as pd
import numpy as np
import folium
from streamlit_folium import folium_static
from datetime import datetime, timedelta
import plotly.graph_objects as go
import plotly.express as px
from io import BytesIO
import json

# Page configuration
st.set_page_config(
    page_title="Smart Helmet Companion",
    page_icon="🏍️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main {
        padding: 0rem 1rem;
    }
    .stAlert {
        padding: 1rem;
        border-radius: 0.5rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 0.5rem 0;
    }
    h1 {
        color: #1f77b4;
    }
    </style>
    """, unsafe_allow_html=True)

# Initialize session state
if 'helmet_connected' not in st.session_state:
    st.session_state.helmet_connected = False
if 'emergency_contacts' not in st.session_state:
    st.session_state.emergency_contacts = []
if 'ride_history' not in st.session_state:
    st.session_state.ride_history = []
if 'current_location' not in st.session_state:
    st.session_state.current_location = [13.0827, 80.2707]  # Chennai coordinates
if 'battery_level' not in st.session_state:
    st.session_state.battery_level = 85
if 'sensitivity' not in st.session_state:
    st.session_state.sensitivity = 50
if 'accident_detected' not in st.session_state:
    st.session_state.accident_detected = False

# Sidebar Navigation
st.sidebar.title("🏍️ Smart Helmet")
st.sidebar.markdown("---")

menu = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Live Tracking", "Ride History", "Emergency Contacts", 
     "Settings", "Safety Checklist", "Analytics"]
)

st.sidebar.markdown("---")

# Connection Status
if st.session_state.helmet_connected:
    st.sidebar.success("✅ Helmet Connected")
    if st.sidebar.button("Disconnect Helmet"):
        st.session_state.helmet_connected = False
        st.rerun()
else:
    st.sidebar.warning("⚠️ Helmet Disconnected")
    if st.sidebar.button("Connect Helmet"):
        st.session_state.helmet_connected = True
        st.rerun()

# Battery Status
st.sidebar.markdown("### 🔋 Battery Status")
st.sidebar.progress(st.session_state.battery_level / 100)
st.sidebar.text(f"{st.session_state.battery_level}%")

# ==================== DASHBOARD PAGE ====================
if menu == "Dashboard":
    st.title("📊 Dashboard")
    
    if st.session_state.accident_detected:
        st.error("🚨 ACCIDENT DETECTED! Emergency services have been notified.")
        col1, col2 = st.columns(2)
        with col1:
            if st.button("False Alarm - Cancel Alert"):
                st.session_state.accident_detected = False
                st.success("Alert cancelled")
                st.rerun()
        with col2:
            st.button("Confirm Emergency", type="primary")
    
    # Quick Stats
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Rides", len(st.session_state.ride_history), "↑ 3 this week")
    
    with col2:
        total_distance = sum([ride.get('distance', 0) for ride in st.session_state.ride_history])
        st.metric("Total Distance", f"{total_distance:.1f} km", "↑ 45 km")
    
    with col3:
        st.metric("Safety Score", "92/100", "↑ 5 points")
    
    with col4:
        st.metric("Emergency Contacts", len(st.session_state.emergency_contacts), "")
    
    st.markdown("---")
    
    # Recent Activity
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("🗺️ Current Location")
        m = folium.Map(location=st.session_state.current_location, zoom_start=13)
        folium.Marker(
            st.session_state.current_location,
            popup="Your Current Location",
            tooltip="You are here",
            icon=folium.Icon(color='red', icon='motorcycle', prefix='fa')
        ).add_to(m)
        folium_static(m, width=700, height=400)
    
    with col2:
        st.subheader("⚡ Quick Actions")
        
        if st.button("🚨 Send Emergency Alert", use_container_width=True):
            st.session_state.accident_detected = True
            st.rerun()
        
        if st.button("📍 Share Location", use_container_width=True):
            st.success("Location shared with emergency contacts!")
        
        if st.button("🎯 Start New Ride", use_container_width=True):
            new_ride = {
                'date': datetime.now().strftime("%Y-%m-%d %H:%M"),
                'distance': np.random.uniform(5, 50),
                'duration': np.random.uniform(10, 120),
                'avg_speed': np.random.uniform(20, 60),
                'safety_score': np.random.randint(70, 100)
            }
            st.session_state.ride_history.append(new_ride)
            st.success("Ride started! Stay safe!")
        
        st.markdown("---")
        st.subheader("🛡️ Helmet Status")
        st.info(f"✅ Connected\n🔋 Battery: {st.session_state.battery_level}%\n📶 Signal: Strong")

# ==================== LIVE TRACKING PAGE ====================
elif menu == "Live Tracking":
    st.title("📍 Live Tracking")
    
    col1, col2 = st.columns([3, 1])
    
    with col1:
        st.subheader("Real-time GPS Location")
        
        # Simulate route
        route_points = [
            [13.0827, 80.2707],
            [13.0847, 80.2727],
            [13.0867, 80.2747],
            [13.0887, 80.2767]
        ]
        
        m = folium.Map(location=st.session_state.current_location, zoom_start=14)
        
        # Add route
        folium.PolyLine(
            route_points,
            color='blue',
            weight=5,
            opacity=0.7
        ).add_to(m)
        
        # Add markers
        folium.Marker(
            route_points[0],
            popup="Start",
            icon=folium.Icon(color='green', icon='play')
        ).add_to(m)
        
        folium.Marker(
            route_points[-1],
            popup="Current Location",
            icon=folium.Icon(color='red', icon='motorcycle', prefix='fa')
        ).add_to(m)
        
        folium_static(m, width=900, height=600)
    
    with col2:
        st.subheader("📊 Live Stats")
        
        # Speed gauge
        speed = np.random.uniform(30, 80)
        fig = go.Figure(go.Indicator(
            mode="gauge+number",
            value=speed,
            title={'text': "Speed (km/h)"},
            gauge={
                'axis': {'range': [None, 120]},
                'bar': {'color': "darkblue"},
                'steps': [
                    {'range': [0, 40], 'color': "lightgray"},
                    {'range': [40, 80], 'color': "gray"},
                    {'range': [80, 120], 'color': "red"}
                ]
            }
        ))
        fig.update_layout(height=250)
        st.plotly_chart(fig, use_container_width=True)
        
        st.metric("Duration", "45 min")
        st.metric("Distance", "32.5 km")
        st.metric("Avg Speed", "43 km/h")
        
        st.markdown("---")
        st.subheader("📱 Navigation")
        
        if st.button("🎯 Navigate Home", use_container_width=True):
            st.success("Navigation started!")
        
        if st.button("⛽ Find Fuel Station", use_container_width=True):
            st.info("Nearest station: 2.3 km")
        
        if st.button("🏥 Nearest Hospital", use_container_width=True):
            st.info("Apollo Hospital: 5.1 km")

# ==================== RIDE HISTORY PAGE ====================
elif menu == "Ride History":
    st.title("📜 Ride History")
    
    # Generate sample data if empty
    if not st.session_state.ride_history:
        for i in range(10):
            st.session_state.ride_history.append({
                'date': (datetime.now() - timedelta(days=i)).strftime("%Y-%m-%d %H:%M"),
                'distance': np.random.uniform(5, 50),
                'duration': np.random.uniform(10, 120),
                'avg_speed': np.random.uniform(20, 60),
                'safety_score': np.random.randint(70, 100)
            })
    
    # Summary stats
    col1, col2, col3 = st.columns(3)
    
    df = pd.DataFrame(st.session_state.ride_history)
    
    with col1:
        st.metric("Total Rides", len(df))
        st.metric("Total Distance", f"{df['distance'].sum():.1f} km")
    
    with col2:
        st.metric("Total Time", f"{df['duration'].sum()/60:.1f} hours")
        st.metric("Avg Speed", f"{df['avg_speed'].mean():.1f} km/h")
    
    with col3:
        st.metric("Best Safety Score", f"{df['safety_score'].max()}/100")
        st.metric("Avg Safety Score", f"{df['safety_score'].mean():.0f}/100")
    
    st.markdown("---")
    
    # Charts
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📈 Distance Over Time")
        fig = px.line(df, x='date', y='distance', markers=True)
        fig.update_layout(height=300)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("🛡️ Safety Score Trend")
        fig = px.line(df, x='date', y='safety_score', markers=True)
        fig.update_layout(height=300)
        st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    st.subheader("📋 Detailed History")
    
    # Display table
    st.dataframe(
        df.style.highlight_max(subset=['safety_score'], color='lightgreen')
          .highlight_min(subset=['safety_score'], color='lightcoral'),
        use_container_width=True
    )
    
    # Export button
    csv = df.to_csv(index=False)
    st.download_button(
        label="📥 Download History (CSV)",
        data=csv,
        file_name="ride_history.csv",
        mime="text/csv"
    )

# ==================== EMERGENCY CONTACTS PAGE ====================
elif menu == "Emergency Contacts":
    st.title("🚨 Emergency Contacts")
    
    st.info("📞 These contacts will be notified immediately in case of an accident")
    
    # Add new contact
    with st.expander("➕ Add New Contact", expanded=False):
        with st.form("add_contact"):
            col1, col2 = st.columns(2)
            with col1:
                name = st.text_input("Name")
                phone = st.text_input("Phone Number")
            with col2:
                relationship = st.selectbox("Relationship", 
                    ["Family", "Friend", "Colleague", "Emergency Services"])
                priority = st.selectbox("Priority", ["High", "Medium", "Low"])
            
            if st.form_submit_button("Add Contact"):
                if name and phone:
                    st.session_state.emergency_contacts.append({
                        'name': name,
                        'phone': phone,
                        'relationship': relationship,
                        'priority': priority
                    })
                    st.success(f"✅ {name} added to emergency contacts!")
                    st.rerun()
    
    st.markdown("---")
    
    # Display contacts
    if st.session_state.emergency_contacts:
        st.subheader("📱 Your Emergency Contacts")
        
        for idx, contact in enumerate(st.session_state.emergency_contacts):
            col1, col2, col3, col4, col5 = st.columns([3, 2, 2, 1, 1])
            
            with col1:
                st.write(f"**{contact['name']}**")
            with col2:
                st.write(contact['phone'])
            with col3:
                st.write(contact['relationship'])
            with col4:
                priority_color = {"High": "🔴", "Medium": "🟡", "Low": "🟢"}
                st.write(f"{priority_color[contact['priority']]} {contact['priority']}")
            with col5:
                if st.button("🗑️", key=f"delete_{idx}"):
                    st.session_state.emergency_contacts.pop(idx)
                    st.rerun()
            
            st.markdown("---")
    else:
        st.warning("⚠️ No emergency contacts added yet. Please add at least one contact.")
    
    # Test alert
    if st.session_state.emergency_contacts:
        st.markdown("### 🧪 Test Alert System")
        if st.button("Send Test Alert to All Contacts"):
            st.success("✅ Test alert sent to all emergency contacts!")
            for contact in st.session_state.emergency_contacts:
                st.write(f"✉️ Sent to {contact['name']} ({contact['phone']})")

# ==================== SETTINGS PAGE ====================
elif menu == "Settings":
    st.title("⚙️ Settings")
    
    tab1, tab2, tab3, tab4 = st.tabs(["🔔 Notifications", "🎯 Sensitivity", "🔗 Connectivity", "👤 Profile"])
    
    with tab1:
        st.subheader("Notification Settings")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.checkbox("Accident Detection Alerts", value=True)
            st.checkbox("Low Battery Warnings", value=True)
            st.checkbox("Speed Limit Warnings", value=False)
            st.checkbox("Maintenance Reminders", value=True)
        
        with col2:
            st.checkbox("Ride Start/End Notifications", value=True)
            st.checkbox("Emergency Contact Updates", value=True)
            st.checkbox("Safety Tips", value=True)
            st.checkbox("Weather Alerts", value=False)
        
        st.markdown("---")
        st.subheader("Alert Sound")
        alert_sound = st.selectbox("Choose Alert Tone", 
            ["Default", "Siren", "Beep", "Chime", "Voice"])
        
        volume = st.slider("Alert Volume", 0, 100, 80)
    
    with tab2:
        st.subheader("Accident Detection Sensitivity")
        
        st.info("ℹ️ Higher sensitivity may result in false alarms. Lower sensitivity might miss minor accidents.")
        
        sensitivity = st.slider(
            "Sensitivity Level",
            0, 100, st.session_state.sensitivity,
            help="Adjust based on your riding style"
        )
        st.session_state.sensitivity = sensitivity
        
        if sensitivity < 30:
            st.warning("⚠️ Low sensitivity - Only severe impacts will be detected")
        elif sensitivity > 70:
            st.warning("⚠️ High sensitivity - May trigger false alarms")
        else:
            st.success("✅ Optimal sensitivity range")
        
        st.markdown("---")
        st.subheader("🧪 Test Detection")
        
        col1, col2, col3 = st.columns(3)
        with col1:
            if st.button("Test Minor Impact"):
                if sensitivity > 50:
                    st.success("✅ Would trigger alert")
                else:
                    st.info("ℹ️ Would NOT trigger alert")
        
        with col2:
            if st.button("Test Medium Impact"):
                if sensitivity > 30:
                    st.success("✅ Would trigger alert")
                else:
                    st.info("ℹ️ Would NOT trigger alert")
        
        with col3:
            if st.button("Test Severe Impact"):
                st.success("✅ Would trigger alert")
    
    with tab3:
        st.subheader("Connectivity Settings")
        
        st.markdown("#### Bluetooth Connection")
        col1, col2 = st.columns([3, 1])
        with col1:
            st.text_input("Helmet Device Name", value="SmartHelmet_001", disabled=True)
        with col2:
            st.button("🔄 Reconnect")
        
        st.markdown("#### GPS Settings")
        gps_mode = st.radio("GPS Mode", 
            ["High Accuracy", "Balanced", "Battery Saving"])
        
        st.checkbox("Enable GPS Auto-Start", value=True)
        
        st.markdown("#### Network Settings")
        st.checkbox("Enable Mobile Data for Alerts", value=True)
        st.checkbox("Allow WiFi Connection", value=True)
        st.checkbox("Offline Mode (Save data locally)", value=False)
    
    with tab4:
        st.subheader("User Profile")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.text_input("Full Name", value="Rider Name")
            st.text_input("Email", value="rider@example.com")
            st.text_input("Phone", value="+91 98765 43210")
        
        with col2:
            st.text_input("Blood Group", value="O+")
            st.text_input("Bike Model", value="Honda Activa")
            st.text_input("Helmet Model", value="SmartHelmet Pro")
        
        st.text_area("Medical Conditions / Allergies", 
            placeholder="Enter any medical conditions emergency services should know about")
        
        if st.button("💾 Save Profile", type="primary"):
            st.success("✅ Profile updated successfully!")

# ==================== SAFETY CHECKLIST PAGE ====================
elif menu == "Safety Checklist":
    st.title("✅ Pre-Ride Safety Checklist")
    
    st.info("🛡️ Complete this checklist before every ride for maximum safety")
    
    checklist_items = [
        ("Helmet properly worn and fastened", "helmet"),
        ("Helmet battery charged (>20%)", "battery"),
        ("GPS signal acquired", "gps"),
        ("Emergency contacts configured", "contacts"),
        ("Bike lights functioning", "lights"),
        ("Tire pressure checked", "tire"),
        ("Mirrors adjusted", "mirror"),
        ("Brake system working", "brake"),
        ("Fuel level adequate", "fuel"),
        ("Weather conditions checked", "weather")
    ]
    
    col1, col2 = st.columns(2)
    
    completed = 0
    
    for idx, (item, key) in enumerate(checklist_items):
        if idx < 5:
            with col1:
                if st.checkbox(item, key=f"check_{key}"):
                    completed += 1
        else:
            with col2:
                if st.checkbox(item, key=f"check_{key}"):
                    completed += 1
    
    st.markdown("---")
    
    progress = completed / len(checklist_items)
    st.progress(progress)
    st.write(f"**Completion: {completed}/{len(checklist_items)} items ({progress*100:.0f}%)**")
    
    if completed == len(checklist_items):
        st.success("🎉 All checks complete! You're ready to ride safely!")
        if st.button("🚀 Start Ride", type="primary", use_container_width=True):
            st.balloons()
            st.success("Ride started! Stay safe on the road!")
    elif completed >= len(checklist_items) * 0.7:
        st.warning("⚠️ Almost ready! Complete all items for optimal safety.")
    else:
        st.error("❌ Please complete the checklist before riding.")
    
    st.markdown("---")
    
    # Safety Tips
    st.subheader("💡 Safety Tips")
    
    tips = [
        "🏍️ Always wear your helmet, even for short distances",
        "🌙 Use high-beam lights during night rides",
        "🌧️ Reduce speed during rain and maintain safe distance",
        "📱 Avoid using phone while riding - use voice commands",
        "👀 Always check blind spots before changing lanes",
        "⏱️ Take breaks every 2 hours on long rides",
        "🚦 Follow traffic rules and speed limits",
        "👕 Wear visible/reflective clothing"
    ]
    
    for tip in tips:
        st.write(tip)

# ==================== ANALYTICS PAGE ====================
elif menu == "Analytics":
    st.title("📊 Riding Analytics")
    
    # Generate sample data
    if not st.session_state.ride_history:
        for i in range(30):
            st.session_state.ride_history.append({
                'date': (datetime.now() - timedelta(days=i)).strftime("%Y-%m-%d %H:%M"),
                'distance': np.random.uniform(5, 50),
                'duration': np.random.uniform(10, 120),
                'avg_speed': np.random.uniform(20, 60),
                'safety_score': np.random.randint(70, 100)
            })
    
    df = pd.DataFrame(st.session_state.ride_history)
    df['date'] = pd.to_datetime(df['date'])
    df['day'] = df['date'].dt.day_name()
    
    # Time period selector
    period = st.selectbox("Select Time Period", ["Last 7 Days", "Last 30 Days", "All Time"])
    
    st.markdown("---")
    
    # Key metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Distance", f"{df['distance'].sum():.1f} km")
        st.metric("Avg per Ride", f"{df['distance'].mean():.1f} km")
    
    with col2:
        st.metric("Total Time", f"{df['duration'].sum()/60:.1f} hrs")
        st.metric("Avg Duration", f"{df['duration'].mean():.0f} min")
    
    with col3:
        st.metric("Avg Speed", f"{df['avg_speed'].mean():.1f} km/h")
        st.metric("Max Speed", f"{df['avg_speed'].max():.1f} km/h")
    
    with col4:
        st.metric("Safety Score", f"{df['safety_score'].mean():.0f}/100")
        st.metric("Best Score", f"{df['safety_score'].max()}/100")
    
    st.markdown("---")
    
    # Charts
    tab1, tab2, tab3 = st.tabs(["📈 Trends", "📅 Patterns", "🏆 Achievements"])
    
    with tab1:
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Distance Trend")
            fig = px.area(df.sort_values('date'), x='date', y='distance')
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            st.subheader("Safety Score Trend")
            fig = px.line(df.sort_values('date'), x='date', y='safety_score', markers=True)
            st.plotly_chart(fig, use_container_width=True)
        
        st.subheader("Speed Distribution")
        fig = px.histogram(df, x='avg_speed', nbins=20)
        st.plotly_chart(fig, use_container_width=True)
    
    with tab2:
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Rides by Day of Week")
            day_counts = df['day'].value_counts()
            fig = px.bar(x=day_counts.index, y=day_counts.values)
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            st.subheader("Average Distance by Day")
            day_avg = df.groupby('day')['distance'].mean().sort_values(ascending=False)
            fig = px.bar(x=day_avg.index, y=day_avg.values)
            st.plotly_chart(fig, use_container_width=True)
        
        st.subheader("Riding Patterns")
        st.write("🌅 Most active time: Morning (7 AM - 10 AM)")
        st.write("📅 Most active day: Monday")
        st.write("🛣️ Average ride distance: {:.1f} km".format(df['distance'].mean()))
    
    with tab3:
        st.subheader("🏆 Achievements Unlocked")
        
        achievements = [
            ("🥇 First Ride", "Complete your first ride", True),
            ("🔟 10 Rides", "Complete 10 rides", len(df) >= 10),
            ("💯 Century", "Ride 100 km total", df['distance'].sum() >= 100),
            ("🛡️ Safety Champion", "Maintain 90+ safety score for 5 rides", 
             (df['safety_score'] >= 90).sum() >= 5),
            ("⚡ Speed Demon", "Achieve 80+ km/h average speed", df['avg_speed'].max() >= 80),
            ("🌟 Perfect Week", "Ride every day for a week", False),
            ("🏅 Monthly Warrior", "Complete 30 rides in a month", len(df) >= 30),
            ("🚀 Distance King", "Ride 500 km total", df['distance'].sum() >= 500),
        ]
        
        col1, col2 = st.columns(2)
        
        for idx, (title, desc, unlocked) in enumerate(achievements):
            if idx % 2 == 0:
                with col1:
                    if unlocked:
                        st.success(f"**{title}** ✅\n\n{desc}")
                    else:
                        st.info(f"**{title}** 🔒\n\n{desc}")
            else:
                with col2:
                    if unlocked:
                        st.success(f"**{title}** ✅\n\n{desc}")
                    else:
                        st.info(f"**{title}** 🔒\n\n{desc}")
        
        unlocked_count = sum([a[2] for a in achievements])
        st.markdown("---")
        st.write(f"### Progress: {unlocked_count}/{len(achievements)} achievements unlocked")
        st.progress(unlocked_count / len(achievements))

# Footer
st.markdown("---")
st.markdown("""
    <div style='text-align: center; color: gray;'>
        <p>Smart Helmet Companion App v1.0 | 🛡️ Stay Safe, Ride Smart</p>
        <p>Emergency Hotline: 108 | Support: support@smarthelmet.com</p>
    </div>
    """, unsafe_allow_html=True)