from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

class MyTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        """
        Cette méthode est appelée pour créer le token.
        C'est ici que les données par défaut sont ajoutées.
        """
        token = super().get_token(user)

        # Ajoutez ici des données personnalisées à l'access token
        # Ces données seront dans le payload du token JWT
        token['username'] = user.username
        token['email'] = user.email
        token['is_staff'] = user.is_staff

        return token
