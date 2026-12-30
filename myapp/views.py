from django.shortcuts import render
from django.http import HttpResponseRedirect
from django.urls import reverse



# Create your views here.

pins = [
    {"title": "first eve coffee", "image_url": "https://imgs.search.brave.com/eIscc6bV7ETgkgcwI-AUEiR-xymrO9qe4lLlhca-WUk/rs:fit:500:0:1:0/g:ce/aHR0cHM6Ly9zdC5k/ZXBvc2l0cGhvdG9z/LmNvbS8xMDIwODA0/LzEyNjMvaS80NTAv/ZGVwb3NpdHBob3Rv/c18xMjYzOTI0NS1z/dG9jay1waG90by1j/b2ZmZWUtY3VwLWFu/ZC1zYXVjZXItb24u/anBn"},
    {"title": "first eve coffee", "image_url": "https://imgs.search.brave.com/eIscc6bV7ETgkgcwI-AUEiR-xymrO9qe4lLlhca-WUk/rs:fit:500:0:1:0/g:ce/aHR0cHM6Ly9zdC5k/ZXBvc2l0cGhvdG9z/LmNvbS8xMDIwODA0/LzEyNjMvaS80NTAv/ZGVwb3NpdHBob3Rv/c18xMjYzOTI0NS1z/dG9jay1waG90by1j/b2ZmZWUtY3VwLWFu/ZC1zYXVjZXItb24u/anBn"},
    {"title": "first eve coffee", "image_url": "https://imgs.search.brave.com/eIscc6bV7ETgkgcwI-AUEiR-xymrO9qe4lLlhca-WUk/rs:fit:500:0:1:0/g:ce/aHR0cHM6Ly9zdC5k/ZXBvc2l0cGhvdG9z/LmNvbS8xMDIwODA0/LzEyNjMvaS80NTAv/ZGVwb3NpdHBob3Rv/c18xMjYzOTI0NS1z/dG9jay1waG90by1j/b2ZmZWUtY3VwLWFu/ZC1zYXVjZXItb24u/anBn"},
    {"title": "first eve coffee", "image_url": "https://imgs.search.brave.com/eIscc6bV7ETgkgcwI-AUEiR-xymrO9qe4lLlhca-WUk/rs:fit:500:0:1:0/g:ce/aHR0cHM6Ly9zdC5k/ZXBvc2l0cGhvdG9z/LmNvbS8xMDIwODA0/LzEyNjMvaS80NTAv/ZGVwb3NpdHBob3Rv/c18xMjYzOTI0NS1z/dG9jay1waG90by1j/b2ZmZWUtY3VwLWFu/ZC1zYXVjZXItb24u/anBn"},
    {"title": "first eve coffee", "image_url": "https://imgs.search.brave.com/eIscc6bV7ETgkgcwI-AUEiR-xymrO9qe4lLlhca-WUk/rs:fit:500:0:1:0/g:ce/aHR0cHM6Ly9zdC5k/ZXBvc2l0cGhvdG9z/LmNvbS8xMDIwODA0/LzEyNjMvaS80NTAv/ZGVwb3NpdHBob3Rv/c18xMjYzOTI0NS1z/dG9jay1waG90by1j/b2ZmZWUtY3VwLWFu/ZC1zYXVjZXItb24u/anBn"},
    {"title": "first eve coffee", "image_url": "https://imgs.search.brave.com/eIscc6bV7ETgkgcwI-AUEiR-xymrO9qe4lLlhca-WUk/rs:fit:500:0:1:0/g:ce/aHR0cHM6Ly9zdC5k/ZXBvc2l0cGhvdG9z/LmNvbS8xMDIwODA0/LzEyNjMvaS80NTAv/ZGVwb3NpdHBob3Rv/c18xMjYzOTI0NS1z/dG9jay1waG90by1j/b2ZmZWUtY3VwLWFu/ZC1zYXVjZXItb24u/anBn"},
]




def home(request):
    context = {"pins": pins}
    return render(request, "myapp/home.html", context)
