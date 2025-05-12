# Streamlit

```python
st.set_page_config(layout="wide")
st.button("Button Text", use_container_width=True)
with open(selected_file_path) as f:
        code = f.read()
        st.code(code, language="python")
        st.text_area(
                "Code", value=code, height=300, key="code_editor"
        )

with st.expander("Run Code"):
        exec(code)

st.dataframe(df, hide_index=True)
```


## Streamlit Ace
🔥 Common Ace Themes
Here are some popular Ace themes you can use in your Streamlit app:

🌞 Light Themes
- chrome
- clouds
- crimson_editor
- dawn
- dreamweaver
- eclipse
- github
- iplastic
- solarized_light
- textmate
- xcode

🌚 Dark Themes
- ambiance
- chaos
- clouds_midnight
- cobalt
- gruvbox
- idle_fingers
- kr_theme
- merbivore
- monokai (super popular!)
- pastel_on_dark
- solarized_dark
- terminal
- tomorrow_night
- twilight
- vibrant_ink
