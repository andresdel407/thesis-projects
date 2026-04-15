import pytest
from django.core.exceptions import ValidationError
from pets.models import Category, Pet


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------

@pytest.fixture
def category(db):
    return Category.objects.create(name="Dogs")


@pytest.fixture
def pet(db, category):
    return Pet.objects.create(
        name="Rex",
        category=category,
        status="available",
        age=3,
    )


# ---------------------------------------------------------------------------
# Category model tests
# ---------------------------------------------------------------------------

@pytest.mark.django_db
class TestCategoryModel:

    def test_create_category(self):
        cat = Category.objects.create(name="Cats")
        assert cat.pk is not None
        assert cat.name == "Cats"

    def test_str_representation(self, category):
        assert str(category) == "Dogs"

    def test_name_is_unique(self, category):
        with pytest.raises(Exception):
            Category.objects.create(name="Dogs")

    def test_name_max_length(self):
        long_name = "A" * 101
        cat = Category(name=long_name)
        with pytest.raises(ValidationError):
            cat.full_clean()

    def test_verbose_name_plural(self):
        assert Category._meta.verbose_name_plural == "categories"


# ---------------------------------------------------------------------------
# Pet model tests
# ---------------------------------------------------------------------------

@pytest.mark.django_db
class TestPetModel:

    def test_create_pet(self, pet):
        assert pet.pk is not None
        assert pet.name == "Rex"

    def test_str_representation(self, pet):
        assert str(pet) == "Rex (available)"

    def test_default_status_is_available(self, db, category):
        pet = Pet.objects.create(name="Buddy", category=category)
        assert pet.status == "available"

    def test_default_age_is_zero(self, db, category):
        pet = Pet.objects.create(name="Buddy", category=category)
        assert pet.age == 0

    def test_created_at_is_set_automatically(self, pet):
        assert pet.created_at is not None

    def test_valid_status_choices(self, db, category):
        for status in ("available", "pending", "sold"):
            pet = Pet.objects.create(name=f"Pet-{status}", category=category, status=status)
            assert pet.status == status

    def test_invalid_status_fails_validation(self, db, category):
        pet = Pet(name="Ghost", category=category, status="unknown")
        with pytest.raises(ValidationError):
            pet.full_clean()

    def test_category_nullable(self, db):
        pet = Pet.objects.create(name="Stray", category=None)
        assert pet.category is None

    def test_category_set_null_on_delete(self, db, pet, category):
        category.delete()
        pet.refresh_from_db()
        assert pet.category is None

    def test_age_must_be_non_negative(self, db, category):
        pet = Pet(name="Old", category=category, age=-1)
        with pytest.raises(ValidationError):
            pet.full_clean()

    def test_pets_related_name_on_category(self, pet, category):
        assert pet in category.pets.all()

    def test_filter_by_status(self, db, category):
        Pet.objects.create(name="A", category=category, status="available")
        Pet.objects.create(name="B", category=category, status="sold")
        available = Pet.objects.filter(status="available")
        sold = Pet.objects.filter(status="sold")
        assert available.count() >= 1
        assert sold.count() >= 1
