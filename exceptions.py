class DatabaseError(Exception):
    def __init__(self, message="数据库错误"):
        self.message = message
        super().__init__(self.message)

class BusinessError(Exception):
    def __init__(self, message="业务错误"):
        self.message = message
        super().__init__(self.message)