
from django.shortcuts import get_object_or_404, redirect, render
from django.db.models import Sum
from controlCaja import forms
from controlCaja.models import Caja
from datetime import datetime


def home(request):
    # Mapeo de meses
    MESES_MAP = {
        'Enero': 1, 'Febrero': 2, 'Marzo': 3, 'Abril': 4,
        'Mayo': 5, 'Junio': 6, 'Julio': 7, 'Agosto': 8,
        'Septiembre': 9, 'Octubre': 10, 'Noviembre': 11, 'Diciembre': 12
    }
    MESES_NOMBRES = list(MESES_MAP.keys())

    # Obtener mes y año desde GET o usar valores actuales
    nombre_mes = request.GET.get('mes')
    if nombre_mes not in MESES_MAP:
        nombre_mes = datetime.now().strftime("%B").capitalize()
        # Traducción si el sistema devuelve en inglés
        traduccion = {
            'January': 'Enero', 'February': 'Febrero', 'March': 'Marzo',
            'April': 'Abril', 'May': 'Mayo', 'June': 'Junio', 'July': 'Julio',
            'August': 'Agosto', 'September': 'Septiembre', 'October': 'Octubre',
            'November': 'Noviembre', 'December': 'Diciembre'
        }
        nombre_mes = traduccion.get(nombre_mes, 'Julio')
    mes = MESES_MAP[nombre_mes]
    anio = int(request.GET.get('anio', datetime.now().year))

    anios = range(2023, 2027)

    # Filtrar caja por mes y año
    caja = Caja.objects.filter(created_at__month=mes, created_at__year=anio).order_by('-created_at')
    total_ingresos = caja.filter(tipo='ingreso').aggregate(total=Sum('monto'))['total'] or 0
    total_gastos = caja.filter(tipo='gasto').aggregate(total=Sum('monto'))['total'] or 0
    total_cigarros = caja.filter(tipo='cigarro').aggregate(total=Sum('monto'))['total'] or 0
    balance = total_ingresos - total_gastos

    if request.method == 'POST':
        form = forms.RegistroForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = forms.RegistroForm()

    context = {
        'caja': caja,
        'total_ingresos': total_ingresos,
        'total_gastos': total_gastos,
        'balance': balance,
        'form': form,
        'meses': MESES_NOMBRES,
        'anios': anios,
        'mes': nombre_mes,
        'anio': anio,
        'total_cigarros': total_cigarros,
    }
    return render(request, 'home.html', context)


def eliminar_registro(request, id):
    registro = get_object_or_404(Caja, id=id)
    registro.delete()
    return redirect('home')