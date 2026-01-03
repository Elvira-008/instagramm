from .models import UserProfile, City, HashTag
from django_filters import filterset


class UserFilter(filterset.FilterSet):
    class Meta:
        model = UserProfile
        fields = {'user_name', 'is_official'}


class CityFilter(filterset.FilterSet):
    class Meta:
        model = City
        fields = {'city_name'}


class HashTagFilter(filterset.FilterSet):
    class Meta:
        model = HashTag
        fields = {'hashtag_name'}

