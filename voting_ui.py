from PyQt6.QtWidgets import QWidget
from PyQt6.QtCore import Qt
from gui import Ui_VotingWindow
from voter_manager import VoterManager, DuplicateVoteError, InvalidIDError

class VotingWindow(QWidget):
    def __init__(self):
        super().__init__()
        #UI Setup
        self.ui = Ui_VotingWindow()
        self.ui.setupUi(self)

        #Creates an instance of the manager to handle data operations
        self.manager = VoterManager("votes.csv")

        #When the button is clicked, runs the submit vote function
        self.ui.button_submit.clicked.connect(self.submit_vote)
        self.ui.label_message.setText("")  # Clear any default text

        #Initialize results display
        self.update_results_display()

    def set_message(self, text, color="black"):
        self.ui.label_message.setText(text)
        #Applies CSS styling to change text color
        self.ui.label_message.setStyleSheet(f"color: {color}; font-weight: bold;")

    def update_results_display(self):
        try:
            counts = self.manager.get_vote_counts()
            result_text = f"Isabella: {counts['Isabella']}  |  Genji: {counts['Genji']}  |  Hannah: {counts['Hannah']}"
            self.ui.label_results.setText(result_text)
        except Exception as e:
            self.ui.label_results.setText("Error loading results")

    def get_selected_candidate(self):
        # Checks which radio button is active and returns the candidate name.
        if self.ui.radio_isabella.isChecked():
            return "Isabella"
        elif self.ui.radio_genji.isChecked():
            return "Genji"
        elif self.ui.radio_hannah.isChecked():
            return "Hannah"
        return None

    def clear_form(self):
        # Resets the UI input fields for the next voter.
        self.ui.input_id.clear()

        # Sets buttons to unexclusive so we can unselect all options
        self.ui.radio_isabella.setAutoExclusive(False)
        self.ui.radio_genji.setAutoExclusive(False)
        self.ui.radio_hannah.setAutoExclusive(False)

        self.ui.radio_isabella.setChecked(False)
        self.ui.radio_genji.setChecked(False)
        self.ui.radio_hannah.setChecked(False)

        # Set back to exclusive for normal operation
        self.ui.radio_isabella.setAutoExclusive(True)
        self.ui.radio_genji.setAutoExclusive(True)
        self.ui.radio_hannah.setAutoExclusive(True)

    def submit_vote(self):
        raw_id = self.ui.input_id.text()
        candidate = self.get_selected_candidate()

        # Check if a candidate was actually selected
        if not candidate:
            self.set_message("Please select a candidate", "red")
            return

        # Validate the ID
        try:
            clean_id = self.manager.validate_id(raw_id)
        except InvalidIDError as e:
            self.set_message(str(e), "red")
            self.ui.input_id.clear()
            self.ui.input_id.setFocus()
            return

        # Attempt to save the vote
        try:
            self.manager.record_vote(clean_id, candidate)
        except DuplicateVoteError:
            self.set_message("ID has already voted", "red")
            return
        except Exception:
            self.set_message("System Error: Could not save", "red")
            return

        # Show green text, reset form, and update results
        self.set_message(f"Vote recorded for {candidate}", "green")
        self.clear_form()
        self.update_results_display()