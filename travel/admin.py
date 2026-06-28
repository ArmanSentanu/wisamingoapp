from django.contrib import admin
from .models import Booking, Destination, HelpArticle, Review, Room, UserProfile


@admin.register(Destination)
class DestinationAdmin(admin.ModelAdmin):
    list_display = ('name', 'location', 'slug')
    search_fields = ('name', 'location')
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ('name', 'destination', 'price_number', 'category', 'hotel_type', 'capacity', 'is_active')
    list_filter = ('destination', 'category', 'hotel_type', 'is_active')
    search_fields = ('name', 'destination__name', 'location', 'badge')
    prepopulated_fields = {'slug': ('name',)}


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'phone', 'birth_date', 'address', 'favorite_destination')
    search_fields = ('user__username', 'user__email', 'phone', 'address')


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('booking_code', 'user', 'room', 'checkin', 'checkout', 'rooms_count', 'total_price', 'status')
    list_filter = ('status', 'room__destination')
    search_fields = ('booking_code', 'user__username', 'user__email', 'room__name')


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('name', 'room', 'rating', 'time')
    list_filter = ('rating', 'room')
    search_fields = ('name', 'text', 'room__name')


@admin.register(HelpArticle)
class HelpArticleAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'slug')
    list_filter = ('category',)
    search_fields = ('title', 'category', 'intro')
    prepopulated_fields = {'slug': ('title',)}
