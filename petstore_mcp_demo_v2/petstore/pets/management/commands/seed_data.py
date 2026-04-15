"""
Comando Django para poblar la base de datos con datos de prueba.
Uso: python manage.py seed_data
"""

from django.core.management.base import BaseCommand
from pets.models import Category, Pet


SEED_DATA = {
    "categories": [
        "Dogs",
        "Cats",
        "Birds",
        "Reptiles",
        "Fish",
    ],
    "pets": [
        # Dogs
        {"name": "Buddy",   "category": "Dogs",     "status": "available", "age": 3},
        {"name": "Max",     "category": "Dogs",     "status": "available", "age": 5},
        {"name": "Bella",   "category": "Dogs",     "status": "pending",   "age": 2},
        {"name": "Charlie", "category": "Dogs",     "status": "sold",      "age": 4},
        # Cats
        {"name": "Luna",    "category": "Cats",     "status": "available", "age": 1},
        {"name": "Milo",    "category": "Cats",     "status": "available", "age": 6},
        {"name": "Nala",    "category": "Cats",     "status": "pending",   "age": 3},
        # Birds
        {"name": "Kiwi",    "category": "Birds",    "status": "available", "age": 2},
        {"name": "Mango",   "category": "Birds",    "status": "sold",      "age": 1},
        # Reptiles
        {"name": "Spike",   "category": "Reptiles", "status": "available", "age": 4},
        {"name": "Draco",   "category": "Reptiles", "status": "pending",   "age": 7},
        # Fish
        {"name": "Nemo",    "category": "Fish",     "status": "available", "age": 1},
        {"name": "Dory",    "category": "Fish",     "status": "available", "age": 2},
    ],
}


class Command(BaseCommand):
    help = "Pobla la base de datos con datos de prueba para la demo PetStore"

    def handle(self, *args, **kwargs):
        self.stdout.write("🌱 Iniciando seed de datos...\n")

        # Limpiar datos existentes
        Pet.objects.all().delete()
        Category.objects.all().delete()
        self.stdout.write("  🗑️  Base de datos limpiada\n")

        # Crear categorías
        categories = {}
        for cat_name in SEED_DATA["categories"]:
            cat = Category.objects.create(name=cat_name)
            categories[cat_name] = cat
            self.stdout.write(f"  ✅ Categoría creada: {cat_name}")

        self.stdout.write("")

        # Crear mascotas
        for pet_data in SEED_DATA["pets"]:
            pet = Pet.objects.create(
                name=pet_data["name"],
                category=categories[pet_data["category"]],
                status=pet_data["status"],
                age=pet_data["age"],
            )
            icon = {"available": "🟢", "pending": "🟡", "sold": "🔴"}.get(pet.status, "⚪")
            self.stdout.write(
                f"  {icon} {pet.name:<10} | {pet_data['category']:<10} | "
                f"{pet.status:<10} | {pet.age} años"
            )

        total_pets = Pet.objects.count()
        total_cats = Category.objects.count()

        self.stdout.write(f"\n✨ Seed completado:")
        self.stdout.write(f"   📦 {total_cats} categorías creadas")
        self.stdout.write(f"   🐾 {total_pets} mascotas creadas")
        self.stdout.write(f"\n🌐 Endpoints disponibles:")
        self.stdout.write(f"   http://localhost:8000/api/pets/")
        self.stdout.write(f"   http://localhost:8000/api/categories/")
        self.stdout.write(f"   http://localhost:8000/api/pets/by-status/?status=available")
