import csv
import os

# Raised when a voter ID tries to vote more than once
class DuplicateVoteError(Exception):
    pass

# Raised when a voter ID is missing or invalid
class InvalidIDError(Exception):
    pass

# Handles voter validation, recording votes, and counting results
class VoterManager:
    # List of valid candidates
    CANDIDATES = ["Isabella", "Genji", "Hannah"]

    # Initializes the voter manager and loads existing votes
    def __init__(self, csv_path="votes.csv"):
        self.csv_path = csv_path
        self.voted_ids = set()
        self._load_existing_votes()

    # Loads voter IDs from the CSV file to prevent duplicate votes
    def _load_existing_votes(self):
        if not os.path.exists(self.csv_path):
            return

        try:
            with open(self.csv_path, "r", newline="", encoding="utf-8") as f:
                reader = csv.reader(f)
                rows = list(reader)

                # Check for header and skip it
                if rows and rows[0] == ["ID", "Candidate"]:
                    rows = rows[1:]

                # Store existing voter IDs
                for row in rows:
                    if len(row) >= 1:
                        self.voted_ids.add(row[0].strip())
        except Exception as e:
            print(f"Error loading CSV: {e}")

    # Validates that the voter ID is present, numeric, and reasonable length
    def validate_id(self, vid):
        if not vid:
            raise InvalidIDError("ID is required")

        vid = vid.strip()

        if not vid.isdigit():
            raise InvalidIDError("ID must be numeric")

        if len(vid) > 20:
            raise InvalidIDError("ID is too long")

        return vid

    # Records a vote to the CSV file
    def record_vote(self, vid, candidate):
        # Prevent duplicate voting
        if vid in self.voted_ids:
            raise DuplicateVoteError("ID has already voted")

        # Ensure candidate is valid
        if candidate not in self.CANDIDATES:
            raise ValueError("Invalid candidate selected")

        # Determine whether the CSV header should be written
        write_header = not os.path.exists(self.csv_path) or os.path.getsize(self.csv_path) == 0

        try:
            with open(self.csv_path, "a", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                if write_header:
                    writer.writerow(["ID", "Candidate"])
                writer.writerow([vid, candidate])

            # Track that this ID has voted
            self.voted_ids.add(vid)
        except OSError:
            raise Exception("File permission error")

    # Counts votes for each candidate from the CSV file
    def get_vote_counts(self):
        counts = {name: 0 for name in self.CANDIDATES}

        if not os.path.exists(self.csv_path):
            return counts

        try:
            with open(self.csv_path, "r", encoding="utf-8") as f:
                reader = csv.reader(f)
                rows = list(reader)

                # Skip header
                if rows and rows[0] == ["ID", "Candidate"]:
                    rows = rows[1:]

                # Tally votes
                for row in rows:
                    if len(row) > 1:
                        candidate = row[1]
                        if candidate in counts:
                            counts[candidate] += 1
        except Exception:
            pass

        return counts
