1) test_registration - проверки на регистрацию
    def test_successful_registration - успешная регистрация
    def test_registration_with_existing_email_fails - не удалось зарегистрироваться (пользователь с таким email есть)
    def test_registration_without_email_fails - не удалось зарегистрироваться 
    (отсутсвует email)
    def test_registration_without_password_fails - не удалось зарегистрироваться 
    (отсутсвует пароль) 
    def test_registration_with_invalid_password_fails - не удалось зарегистрироваться 
    (короткий пароль) 

2) test_check_entrance - проверки на вход
    def test_login_from_main_page - вход на главной странице по кнопке «Войти в аккаунт» 
    def test_login_personal_account_button - вход через кнопку «Личный кабинет» 
    def test_login_from_registration - вход через кнопку в форме регистрации
    def test_login_from_restore_password_form - вход через кнопку в форме восстановления пароля

3) test_personal_acc - проверки для личного кабинета 
    def test_navigate_to_personal_acc - Проверяет переход по клику на «Личный кабинет».
    def test_navigate_to_personal_acc_and_to_main_by_logo - Проверяет из личного кабинета переход по клику через лого Stellar Burgers
    def test_navigate_to_personal_acc_and_to_main_by_conctructor - Проверяет из личного кабинета переход по клику через Конструктор
    def test_logout_from_personal_acc - Проверяет кнопку Выход из личного кабинета

4) test_move_to_desing - проверки для раздела "Конструктор"
    def test_buns_in_constructor - Проверяет переход к разделу "Булки"    
    def test_sausec_in_constructor - Проверяет переход к разделу "Соусы"
    def test_fillings_in_constructor - Проверяет переход к разделу "Начинки"