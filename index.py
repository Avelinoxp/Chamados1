import streamlit as st
st.title('Sistema de Chamados')
# Criar Lista de Chamados
if 'chamados' not in st.session_state:
    st.session_state.chamados = []

#Abrir chamado
st.subheader('Abrir Chamado')
titulo =st.text_input('Título do Chamado')
descricao = st.text_area('Descrição do Serviço')

if st.button('Abrir Chamado'):
    if titulo != '' and descricao != '':
        chamado = {
            'titulo': titulo,
            'descricao': descricao,
            'status': 'Aberto'
        }
        st.session_state.chamados.append(chamado)
        st.success('Chamado Aberto com Sucesso')
st.subheader('Lista de chamados')
if len(st.session_state.chamados) == 0:
    st.warning('Não há chamados abertos')
else:
    for i,chamado in enumerate(st.session_state.chamados):
        st.write(f'{chamado["titulo"]}')
        st.write(f'Descrição: {chamado["descricao"]}')
        st.write(f'Status: {chamado["status"]}')

        #Alterar status 
        novo_status = st.selectbox(
            'Alterar Status', 
            ['Aberto', 'Em andamento', 'Finalizado'],
            key=f'status_{i}')
        
        #Botão para atualizar o status
        if st.button('Atualizar Status', key=f'btn_{i}'):
            st.session_state.chamados[i]['status'] = novo_status
            st.success('Status atualizado com sucesso') 
            st.rerun()
            st.divider()
        