from .models import Contacts

def contacts_processor(request):
    return {
        'contact': Contacts.objects.first()
    }