import streamlit as st
import pandas as pd

def load_data() -> pd.DataFrame:
    return pd.read_csv('data/iris.csv')


if __name__ == '__main__':
    st.write("⏱️ Rerun:", pd.Timestamp.now())

    st.title('Hello Streamlit')
    st.caption('¡Vamos a ver algunos componente en acción!')

    #Texto

    st.subheader('Esto es un subtitulo en streamlit')
    st.markdown(' _Markdown_, [link](https://docs.streamlit.io/develop/api-reference/configuration/st.set_page_config) :blush:')
    st.text('Esto es un texto en streamlit...')
    st.write('Esto tambien es un texto usando streamlit :material/search: ')

    st.divider()

    #Input Widgets

    #texto
    text_input = st.text_input('Text input')
    text_area = st.text_area('Text Area', max_chars=10)
    select_box = st.selectbox('Pick a name', options=['Pedro', 'Juan', 'Maria'])
    radio = st.radio('Radio ', options=['Pedro', 'Juan', 'Maria'], horizontal=True)

    #Numeric 
    number = st.number_input('Pick a number', min_value=-100, max_value=100, step=10)
    slider = st.slider('Age')

    #Date and time
    date = st.date_input('Your birthday')
    time = st.time_input('Meeting time')

    #Boolean
    check_box = st.checkbox('Check')
    activated = st.toggle('Activate')

    feedback = st.feedback('thumbs')
    st.write(feedback)

    st.divider()

    st.image('image/logo.png')
    df = pd.read_csv('data/iris.csv')
    st.dataframe(df, hide_index=True)

    st.divider()

    

    with st.container(border=True):
        col1, col2, col3 = st.columns(3)
        with col1:
            st.text_input('First name:')
        with col2:
            st.number_input('Age', min_value= 0, max_value=80)
        with col3:
            st.date_input('Birthday')

    tab1, tab2, tab3 = st.tabs(['Tab 1', 'Tab 2', 'Tab 3'])

    with tab1:
        st.image('image/logo.png')

    with tab2:
        st.write('Hello tab 2')

    
    with st.expander('Open to see more'):
        st.write('This is more content')

    st.sidebar.header('Filtro')







