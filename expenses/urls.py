from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import ExpenseViewSet, CategoryViewSet

router = DefaultRouter()
router.register('Category', CategoryViewSet)
router.register('Expense', ExpenseViewSet)

urlpatterns = router.urls
