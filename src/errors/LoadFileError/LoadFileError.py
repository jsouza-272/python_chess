class LoadFileError(Exception):
    def __init__(self, *args, file_path: str, error: str = ""):
        super().__init__(*args)
        self.file_path = file_path
        self.error = error

    def __repr__(self):
        return self.file_path
