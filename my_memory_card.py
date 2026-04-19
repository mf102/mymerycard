from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
        QApplication, QWidget, 
        QHBoxLayout, QVBoxLayout, 
        QGroupBox, QButtonGroup, QRadioButton,  
        QPushButton, QLabel)
from random import randint, shuffle 


class Question():
    ''' содержит вопрос, правильный ответ и три неправильных'''
    def __init__(self, question, right_answer, wrong1, wrong2, wrong3):
        self.question = question
        self.right_answer = right_answer
        self.wrong1 = wrong1
        self.wrong2 = wrong2
        self.wrong3 = wrong3


questions_list = [] 
questions_list.append(
        Question('Государственный язык Бразилии', 'Португальский', 'Английский', 'Испанский', 'Бразильский'))
questions_list.append(
        Question('Какого цвета нет на флаге России?', 'Зелёный', 'Красный', 'Белый', 'Синий'))
questions_list.append(
        Question('Национальная хижина якутов', 'Ураса', 'Юрта', 'Иглу', 'Хата'))
questions_list.append(
        Question('Кто был первым царём в династии Романовых?', 'Михаил Фёдорович', 'Пётр I', 'Иван Грозный', 'Алексей Михайлович'))
questions_list.append(
        Question('Какой город был столицей Древней Руси', 'Киев', 'Москва','Санкт-Петербург', 'Новгород'))
questions_list.append(
        Question('Кем был Пётор I', 'Императором, который "прорубил окно в Европу"', 'Полководцем', 'Первым президентом России', 'Коммунистическим лидеров'))
questions_list.append(
        Question('В каком году произошла Великая Октябрьская социалистическая революция', '1917', '1905', '1914', '1922'))
questions_list.append(
        Question('Как звали царя, известного своими жестокими репрессиями и созданием опричнины?', 'Иван Грозный', 'Александр II', 'Борис Годунов', 'Николай II'))
questions_list.append(
        Question('Кто победил в Куликовской битве в 1380 году?', 'Русские войска под руководством Дмитрия Донского', 'Немецкия рыцари', 'Войска Зоролой Орды', 'Шведская армия'))
questions_list.append(
        Question('Какой русский полководец прославился в войне против Наполеона в 1812 году?', 'Михаил Кутузов', 'Александр Суворов', 'Георгий Жуков', 'Михаил Барклай-де-Толли'))
questions_list.append(
        Question('Какой памятник культуры является символом Москвы?', 'Собор Вамилия Блаженного', 'Эрмиаж', 'Мамаев курган', 'Петропаловская крепость'))
questions_list.append(
        Question('Какой император отианил крепостное прамо в России в 1861 году?', 'Александр II' , 'Александр I', 'Николай I', 'Пётр II'))
questions_list.append(
        Question('Какой город был переименован в Ленинград после смерти В.И. Ленина?', 'Санкт-Петербуг (Петроград)', 'Москва', 'Волгоград (Царицын)', 'Екатеринбург'))
questions_list.append(
        Question('Кто является создатилем языка Python?', 'Гвидо ван Россум', 'Линус Торвальдс', 'Бьёрн Страуструп', 'Стив Джобс'))
questions_list.append(
        Question('В каком году начали разрабатывать Python?', '1989', '1970', '1983', '1912'))
questions_list.append(
        Question('Какая была основная цель создания Python?', 'Создать простй и понятный язык для обучения и повышения производительности', 'Разработать язык для создания операционных систем', 'Создать самый быстрый язык программирования в мире', 'Разработать исключительно для веб-браузеров'))
questions_list.append(
        Question('Что такое PEP 8?', 'Руководство по стилю написания кода на Python', 'Специальный алгоритм шифрования данных', 'Новая версия языка Python 8.0', 'Модуль для работы с базами данных'))
questions_list.append(
        Question('Почему переход с Python 2 на  Python 3 был сложнее?', 'Из-за обратной несовместимости версий', 'Python 3 был платным', 'Нужно было покупать новое оборудование', 'Создатель запретил использовать Python 2'))
questions_list.append(
        Question('Что означало прозвище создателя - BDFL?', 'великодушный пожизненный диктатор', 'Лучшей друг всех линуксоидов', 'Большой директор по свободному лицензированию', 'Библиотекарь баз данных и форм'))
questions_list.append(
        Question('Когда прекратилась поддержка Python 2?', '1 января 2020', '31 декабря 1999', '1 апреля 2015', 'Поддержка продолжается до сих пор'))
questions_list.append(
        Question('Какую проблему решает проект PyPy?', 'Проблему производительности через JIT-компиляцию', 'проблему безопасности данных', 'отсутствие графического интерфейса', 'несовместимость с мобильными устройствами'))
questions_list.append(
        Question('Кто теперь управляет развитием Python?', 'Совет по управлению (Steering Council)', 'Только создатель', 'Компания Microsoft', 'Международная организация IEEE'))
questions_list.append(
        Question('Какой пакет стал основой для Data Science в Python?', 'NumPy', 'Django', 'PyGame', 'Turtle'))

app = QApplication([])


btn_OK = QPushButton('Ответить') # кнопка ответа
lb_Question = QLabel('Самый сложный вопрос в мире!') # текст вопроса


RadioGroupBox = QGroupBox("Варианты ответов") # группа на экране для переключателей с ответами


rbtn_1 = QRadioButton('Вариант 1')
rbtn_2 = QRadioButton('Вариант 2')
rbtn_3 = QRadioButton('Вариант 3')
rbtn_4 = QRadioButton('Вариант 4')


RadioGroup = QButtonGroup() # это для группировки переключателей, чтобы управлять их поведением
RadioGroup.addButton(rbtn_1)
RadioGroup.addButton(rbtn_2)
RadioGroup.addButton(rbtn_3)
RadioGroup.addButton(rbtn_4)


layout_ans1 = QHBoxLayout()   
layout_ans2 = QVBoxLayout() # вертикальные будут внутри горизонтального
layout_ans3 = QVBoxLayout()
layout_ans2.addWidget(rbtn_1) # два ответа в первый столбец
layout_ans2.addWidget(rbtn_2)
layout_ans3.addWidget(rbtn_3) # два ответа во второй столбец
layout_ans3.addWidget(rbtn_4)


layout_ans1.addLayout(layout_ans2)
layout_ans1.addLayout(layout_ans3) # разместили столбцы в одной строке


RadioGroupBox.setLayout(layout_ans1) # готова "панель" с вариантами ответов 


AnsGroupBox = QGroupBox("Результат теста")
lb_Result = QLabel('прав ты или нет?') # здесь размещается надпись "правильно" или "неправильно"
lb_Correct = QLabel('ответ будет тут!') # здесь будет написан текст правильного ответа


layout_res = QVBoxLayout()
layout_res.addWidget(lb_Result, alignment=(Qt.AlignLeft | Qt.AlignTop))
layout_res.addWidget(lb_Correct, alignment=Qt.AlignHCenter, stretch=2)
AnsGroupBox.setLayout(layout_res)
layout_line1 = QHBoxLayout() # вопрос
layout_line2 = QHBoxLayout() # варианты ответов или результат теста
layout_line3 = QHBoxLayout() # кнопка "Ответить"


layout_line1.addWidget(lb_Question, alignment=(Qt.AlignHCenter | Qt.AlignVCenter))
layout_line2.addWidget(RadioGroupBox)   
layout_line2.addWidget(AnsGroupBox)  
AnsGroupBox.hide() # скроем панель с ответом, сначала должна быть видна панель вопросов


layout_line3.addStretch(1)
layout_line3.addWidget(btn_OK, stretch=2) # кнопка должна быть большой
layout_line3.addStretch(1)


layout_card = QVBoxLayout()


layout_card.addLayout(layout_line1, stretch=2)
layout_card.addLayout(layout_line2, stretch=8)
layout_card.addStretch(1)
layout_card.addLayout(layout_line3, stretch=1)
layout_card.addStretch(1)
layout_card.setSpacing(5) # пробелы между содержимым
def show_result():
    ''' показать панель ответов '''
    RadioGroupBox.hide()
    AnsGroupBox.show()
    btn_OK.setText('Следующий вопрос')


def show_question():
    ''' показать панель вопросов '''
    RadioGroupBox.show()
    AnsGroupBox.hide()
    btn_OK.setText('Ответить')
    RadioGroup.setExclusive(False) # сняли ограничения, чтобы можно было сбросить выбор радиокнопки
    rbtn_1.setChecked(False)
    rbtn_2.setChecked(False)
    rbtn_3.setChecked(False)
    rbtn_4.setChecked(False)
    RadioGroup.setExclusive(True) # вернули ограничения, теперь только одна радиокнопка может быть выбрана


answers = [rbtn_1, rbtn_2, rbtn_3, rbtn_4]


def ask(q: Question):
    ''' функция записывает значения вопроса и ответов в соответствующие виджеты, 
    при этом варианты ответов распределяются случайным образом'''
    shuffle(answers) # перемешали список из кнопок, теперь на первом месте списка какая-то непредсказуемая кнопка
    answers[0].setText(q.right_answer) # первый элемент списка заполним правильным ответом, остальные - неверными
    answers[1].setText(q.wrong1)
    answers[2].setText(q.wrong2)
    answers[3].setText(q.wrong3)
    lb_Question.setText(q.question) # вопрос
    lb_Correct.setText(q.right_answer) # ответ 
    show_question() # показываем панель вопросов 


def show_correct(res):
    ''' показать результат - установим переданный текст в надпись "результат" и покажем нужную панель '''
    lb_Result.setText(res)
    show_result()


def check_answer():
    ''' если выбран какой-то вариант ответа, то надо проверить и показать панель ответов'''
    if answers[0].isChecked():
        # правильный ответ!
        show_correct('Правильно!')
# window.score += 1
        # print('Статистика\n-Всего вопросов: ', window.total, '\n-Правильных ответов: ', window.score)
        # print('Рейтинг: ', (window.score/window.total*100), '%')
    else:
        if answers[1].isChecked() or answers[2].isChecked() or answers[3].isChecked():
            # неправильный ответ!
            show_correct('Неверно!')
    #         print('Рейтинг: ', (window.score/window.total*100), '%')
    


def next_question():
    ''' задает случайный вопрос из списка '''
    # window.total += 1
    # print('Статистика\n-Всего вопросов: ', window.total, '\n-Правильных ответов: ', window.score)
    cur_question = randint(0, len(questions_list) - 1)  # нам не нужно старое значение, 
                                                        # поэтому можно использовать локальную переменную! 
            # случайно взяли вопрос в пределах списка
            # если внести около сотни слов, то редко будет повторяться
    q = questions_list[cur_question] # взяли вопрос
    ask(q) # спросили


def click_OK():
    ''' определяет, надо ли показывать другой вопрос либо проверить ответ на этот '''
    if btn_OK.text() == 'Ответить':
        check_answer() # проверка ответа
    else:
        next_question() # следующий вопрос


window = QWidget()
window.setLayout(layout_card)
window.setWindowTitle('Memo Card')


btn_OK.clicked.connect(click_OK) # по нажатии на кнопку выбираем, что конкретно происходит


# window.score = 0
# window.total = 0
next_question()
window.resize(400, 300)
window.show()
app.exec()