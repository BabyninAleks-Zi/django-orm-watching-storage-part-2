from datacenter.models import Visit
from django.shortcuts import render


def storage_information_view(request):
    visitors = Visit.objects.filter(leaved_at=None)
    for visitor in visitors:
        non_closed_visits = [
            {
                'who_entered': visitor.passcard.owner_name,
                'entered_at': visitor.entered_at,
                'duration': visitor.format_duration(),
            }
        ]
        context = {
            'non_closed_visits': non_closed_visits,  # не закрытые посещения
        }
    return render(request, 'storage_information.html', context)
