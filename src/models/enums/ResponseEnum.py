from enum import Enum

class ResponseSignal(Enum):
    FILE_VALIDATED_SUCCESS = "file_validate_successfully"
    FILE_VALIDATED_FAILED = "file_validate_failed"
    FILE_TYPE_NOT_SUPPORTED = "file_type_not_supported"
    FILE_SIZE_EXCEEDED = "file_size_exceeded"
    FILE_UPLOADE_SUCCESS = "file_upload_success"
    FILE_UPLOADED_FAILED = "file_upload_failed"
    PROCESSING_SUCCESSS = "processing_sucess"
    PROCESSING_FAILED = "processing_failed"
    