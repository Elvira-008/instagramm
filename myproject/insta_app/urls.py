from django.urls import path, include
from .views import (UserProfileListAPIView, UserProfileDetailAPIView,
                    CityListAPIView, HashTagViewSet, PostListAPIView, PostContentViewSet,
                    PostLikeListAPIView, ReviewListAPIView, ReviewLikeListAPIView, HashTagViewSet,
                    PostContentViewSet, LoginView, LogoutView, RegisterView
                    )
from rest_framework.routers import SimpleRouter

router = SimpleRouter()
router.register(r'hashtag', HashTagViewSet)
router.register(r'postcontent', PostContentViewSet)


urlpatterns = [
    path('', include(router.urls)),
    path('register/',  RegisterView.as_view(), name='register'),
    path('login/',  LoginView.as_view(), name='login'),
    path('logout/',  LogoutView.as_view(), name='logout'),
    path('users/', UserProfileListAPIView.as_view(), name='user_list'),
    path('users/<int:pk>/', UserProfileDetailAPIView.as_view(), name='user_detail'),
    # path('follows/', FollowListAPIView.as_view(), name='follow_list'),
    path('city/<int:pk>/', CityListAPIView.as_view(), name='city_list'),
    path('post/', PostListAPIView.as_view(), name='post_list'),
    path('post_like/', PostLikeListAPIView.as_view(), name='post_like_list'),
    path('review/', ReviewListAPIView.as_view(), name='review_list'),
    path('review_like/', ReviewLikeListAPIView.as_view(), name='review_like_list')

]