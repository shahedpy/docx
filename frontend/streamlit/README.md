# Streamlit

```python
with open(selected_file_path) as f:
        code = f.read()
        st.code(code, language="python")
        st.text_area(
                "Code", value=code, height=300, key="code_editor"
        )

with st.expander("Run Code"):
        exec(code)
```
