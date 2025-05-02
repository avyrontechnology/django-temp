class AuthException(Exception):
    def __init__(self, message):
        self.message = f"{message}"
        super().__init__(self.message)


class OtpManagerException(Exception):
    def __init__(self, message):
        self.message = f"{message}"
        super().__init__(self.message)


class NotificationException(Exception):
    def __init__(self, message):
        self.message = f"{message}"
        super().__init__(self.message)


class TaskSchedulerException(Exception):
    def __init__(self, message):
        self.message = f"{message}"
        super().__init__(self.message)


class PaymentGatewayException(Exception):
    def __init__(self, message):
        self.message = f"{message}"
        super().__init__(self.message)


class OrderException(Exception):
    def __init__(self, message):
        self.message = f"{message}"
        super().__init__(self.message)


class PaymentException(Exception):
    def __init__(self, message):
        self.message = f"{message}"
        super().__init__(self.message)


class RazorpayException(Exception):
    def __init__(self, message):
        self.message = f"{message}"
        super().__init__(self.message)


class EntitlementException(Exception):
    def __init__(self, message):
        self.message = f"{message}"
        super().__init__(self.message)
