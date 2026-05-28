from rest_framework_simplejwt.views import TokenObtainPairView
from .serializer import MyTokenObtainPairSerializer

class MyTokenObtainPairView(TokenObtainPairView):
    """
    Hérite de TokenObtainPairView et utilise notre sérialiseur personnalisé.
    """
    serializer_class = MyTokenObtainPairSerializer




import jwt
import datetime

# Clé secrète de votre application Django (à ne jamais partager !)
SECRET_KEY = "votre_clé_secrète_super_sécurisée"

def generate_access_token(user):
    """
    Génère un token JWT d'accès avec un payload personnalisé.
    """
    # Payload du token
    payload = {
        'user_id': user.id,
        'username': user.username,
        'email': user.email,
        # La date d'expiration est essentielle pour la sécurité.
        'exp': datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(minutes=5),
        # Le temps d'émission du token
        'iat': datetime.datetime.now(datetime.timezone.utc),
    }

    # Création du token signé
    token = jwt.encode(payload, SECRET_KEY, algorithm='HS256')
    return token

# Exemple d'utilisation
class MockUser:
    """
    Une classe mock pour simuler un utilisateur Django.
    """
    def __init__(self, id, username, email):
        self.id = id
        self.username = username
        self.email = email

user = MockUser(id=1, username='john.doe', email='john.doe@example.com')
access_token = generate_access_token(user)

print("Le token JWT généré est :")
print(access_token)

# Vous pouvez décoder le token pour voir le payload (charge utile)
# C'est ce que votre serveur fait à chaque requête pour vérifier le token
decoded_payload = jwt.decode(access_token, SECRET_KEY, algorithms=['HS256'])
print("\nLe payload décodé du token est :")
print(decoded_payload)
