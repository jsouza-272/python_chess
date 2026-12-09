from .LoadFileError import LoadFileError


class InvalidExtension(LoadFileError):
    def __init__(self, *args, file_path):
        super().__init__(*args, file_path=file_path, error="InvalidExtension")
