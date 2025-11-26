"""URL константы для API Stellar Burgers"""

BASE_URL = "https://stellarburgers.education-services.ru"

# User endpoints
USER_REGISTER = f"{BASE_URL}/api/auth/register"
USER_LOGIN = f"{BASE_URL}/api/auth/login"
USER_LOGOUT = f"{BASE_URL}/api/auth/logout"
USER_INFO = f"{BASE_URL}/api/auth/user"
USER_DELETE = f"{BASE_URL}/api/auth/user"

# Token endpoints
TOKEN_REFRESH = f"{BASE_URL}/api/auth/token"

# Order endpoints
ORDER_CREATE = f"{BASE_URL}/api/orders"
ORDER_LIST = f"{BASE_URL}/api/orders"
ORDER_LIST_ALL = f"{BASE_URL}/api/orders/all"

# Ingredients endpoints
INGREDIENTS_GET = f"{BASE_URL}/api/ingredients"

# Password reset endpoints
PASSWORD_RESET = f"{BASE_URL}/api/password-reset"
PASSWORD_RESET_CONFIRM = f"{BASE_URL}/api/password-reset/reset"
