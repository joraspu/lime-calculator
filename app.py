import streamlit as st

# 1. THE FRONTEND INTERFACE (Building the app's visual look)
st.title("Lime Soil Stabilization Calculator")
st.write("Calculate the required lime additive for your road section.")

# These commands automatically create clean, modern input boxes on the screen
length = st.number_input("Road Length (meters)", value=100.0)
width = st.number_input("Road Width (meters)", value=10.0)
depth = st.number_input("Treatment Depth (meters)", value=0.5)
soil_density = st.number_input("Soil Density (tons/m³)", value=1.8)
lime_percentage = st.number_input("Lime Mixture Target (%)", value=5.0) / 100
budgeted_lime = st.number_input("Budgeted Lime (tons)", value=40.0)

# A button to trigger the math
if st.button("Calculate Lime Requirement"):
    
    # 2. THE BACKEND MATH (The logic we wrote earlier)
    volume = length * width * depth
    soil_mass = volume * soil_density
    total_lime_needed = soil_mass * lime_percentage
    
    # 3. THE OUTPUT (Displaying the results visually)
    st.subheader("Results:")
    st.write(f"**Total Volume:** {volume} m³")
    st.write(f"**Total Soil Mass:** {soil_mass} tons")
    
    # Using Streamlit's built in alert boxes for our budget rule!
    if total_lime_needed > budgeted_lime:
        st.error(f"WARNING: You need {total_lime_needed} tons of lime, which exceeds your budget!")
    else:
        st.success(f"SUCCESS: You need {total_lime_needed} tons of lime. You are within budget.")