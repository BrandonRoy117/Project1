import sys
from PyQt6.QtWidgets import QApplication
from voting_ui import VotingWindow

def main():
    #Creates the application
    app = QApplication(sys.argv)

    #Creates the window
    window = VotingWindow()

    #Displays the window
    window.show()

    #Starts the loop for inputs, then ends the code when exited
    sys.exit(app.exec())

#Runs the code
if __name__ == "__main__":
    main()
