from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/merchants/", include("app.merchants.urls")),
    path("api/ledger/", include("app.ledger.urls")),
    path("api/payouts/", include("app.payouts.urls")),
]
