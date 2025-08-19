import streamlit as st 
from factorial import fact 
import os 

def load_users():
    try:
        if os.path.exists('users.txt'):
            with open('users.txt', 'r', encoding = 'utf-8') as f:
                user = [line.strip() for line in f.readlines() if line.strip()]
            return user 
        else:
            st.error('File users.txt không tồn tại')
            return []
    except Exception as e:
        st.error(f'Lỗi khi đọc file users.txt: {e}')
        return []
    
def login_page():
    st.title('Đăng nhập ')

    username = st.text_input('Nhập tên người dùng ')
    if st.button('Đăng nhập', key = 'loggin'):
        if username:
            user = load_users()
            if username in user:
                st.session_state.logged_in = True
                st.session_state.username = username
                st.rerun()
            else:
                st.session_state.show_greeting = True
                st.session_state.username = username
                st.rerun()
        else:
            st.warning('Vui lòng nhập tên người dùng!!')

def factorial_caculator():
    '''Trang tính giai thừa'''
    st.title('Factorial Caculator')
    # hiển thị thông tin user vừa đăng nhập 
    st.write(f'Xin chào, {st.session_state.username}')
    #Nút đăng xuát 
    if st.button('Đăng xuất', key = 'logout'):
        st.session_state.logged_in = False 
        st.session_state.username = ''
        st.rerun()
    
    st.divider()
    n = st.number_input(
        label  = 'Enter a number: ', 
        min_value= 0, 
        max_value= 900, 
        step= 1
    )

    if st.button('Calculator'):
        result = fact(n)
        st.write(f'The factorial of {n} is {result}')
        
def greeting_page():
    st.title('Xin chào')
    st.write(f'Xin chào, {st.session_state.username}')
    st.write('bạn không có quyền truy cập vào trang web')

    if st.button('quay lại đăng nhập'):
        st.session_state.show_greeting = False
        st.session_state.username = ''
        st.rerun()

def main():
    if 'logged_in' not in st.session_state:
        st.session_state.logged_in = False
    if 'username' not in st.session_state:
        st.session_state.username = ''
    if 'show_greeting' not in st.session_state:
        st.session_state.show_greeting = False

    if st.session_state.logged_in:
        factorial_caculator()
    elif st.session_state.show_greeting:
        greeting_page()
    else:
        login_page()

if __name__ == "__main__":
    main()



