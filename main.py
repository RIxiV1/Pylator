from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton, QTextEdit,QComboBox
from deep_translator import GoogleTranslator
from PyQt5.QtGui import QFont
from languages import*


class Home(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()
        self.settings()
        self.button_click()


    def initUI(self):
        self.inputbox = QTextEdit()
        self.outputbox = QTextEdit()
        self.reverse_btn = QPushButton("Reverse")
        self.reset = QPushButton("Reset")
        self.Translate = QPushButton("Translate")
        self.input_option = QComboBox()
        self.output_option= QComboBox()

        self.input_option.addItems(values)
        self.output_option.addItems(values)

        self.title = QLabel("Language Translator")
        self.title.setFont(QFont("Helvetica", 18))
        self.master = QHBoxLayout()

        col1 = QVBoxLayout()
        col2 = QVBoxLayout()

        col1.addWidget(self.title)
        col1.addWidget(self.input_option)
        col1.addWidget(self.output_option)
        col1.addWidget(self.reset)
        col1.addWidget(self.Translate)

        col2.addWidget(self.inputbox)
        col2.addWidget(self.reverse_btn)
        col2.addWidget(self.outputbox)

        self.master.addLayout(col1,20)
        self.master.addLayout(col2,80)
        self.setLayout(self.master)
        self.setStyleSheet("""
            QWidget{
                background-color: #f0f0f0;
            }
            QLabel{
                color: #333;
            }
            QPushButton{
                background-color: #4CAF50;
                color: white;
                border: none;
                padding: 10px 20px;
                text-align: center;
                font-size: 16px;
                margin: 4px 2px;
            }
            QPushButton:hover{  
                background-color: #45a049;
            }
        """)
        
    def settings(self):
        self.setWindowTitle("Pylator")
        self.setGeometry(100,100,800,500)
        self.outputbox.setReadOnly(True)


    def button_click(self):
        self.Translate.clicked.connect(self.translate_click)
        self.reset.clicked.connect(self.reset_app)
        self.reverse_btn.clicked.connect(self.reverse)

    def translate_text(self, text, src_lang, dest_lang):
     return GoogleTranslator(source=src_lang, target=dest_lang).translate(text)

    
    def reverse(self):
        input_lang = self.input_option.currentText()
        output_lang = self.output_option.currentText()

        self.input_option.setCurrentText(output_lang)
        self.output_option.setCurrentText(input_lang)

        input_text = self.inputbox.toPlainText()
        output_text = self.outputbox.toPlainText()

        self.inputbox.setPlainText(output_text)
        self.outputbox.setPlainText(input_text)

    def translate_click(self):
        value_to_key1 = self.input_option.currentText()
        value_to_key2 = self.output_option.currentText()


        key1 = [k for k,v in LANGUAGES.items() if v == value_to_key1]
        key2 = [k for k,v in LANGUAGES.items() if v == value_to_key2]

        text = self.inputbox.toPlainText().strip()
        if not text or not key1 or not key2:
            return

        translated = self.translate_text(text, key1[0], key2[0])
        self.outputbox.setPlainText(translated)
        
    def reset_app(self):
        self.inputbox.clear()
        self.outputbox.clear()


if __name__ == "__main__":
    app = QApplication([])
    main = Home()
    main.show()
    app.exec_()