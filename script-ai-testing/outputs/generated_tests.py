import pytest
import requests

BASE_URL = "http://localhost:8080/v2" # Assuming a common base path like /v2 for OpenAPI petstore

def test_get_pet_by_id_happy_path_and_response_shape():
    """
    Tests the happy path for retrieving a pet by a valid ID and validates its response shape.
    Assumes a pet with ID 1 exists and is accessible.
    """
    pet_id = 1
    response = requests.get(f"{BASE_URL}/pet/{pet_id}")

    assert response.status_code == 200, f"Expected status code 200, got {response.status_code}"
    pet_data = response.json()

    # Basic shape validation for the Pet object
    assert isinstance(pet_data, dict), "Response body should be a dictionary"
    assert "id" in pet_data, "Pet object must contain an 'id' field"
    assert "name" in pet_data, "Pet object must contain a 'name' field"
    assert "status" in pet_data, "Pet object must contain a 'status' field"

    assert isinstance(pet_data["id"], int), "Pet 'id' should be an integer"
    assert isinstance(pet_data["name"], str), "Pet 'name' should be a string"
    assert isinstance(pet_data["status"], str), "Pet 'status' should be a string"

    assert pet_data["id"] == pet_id, f"Expected pet ID {pet_id}, got {pet_data['id']}"

def test_get_pet_by_id_not_found():
    """
    Tests retrieving a pet with an ID that does not exist, expecting a 404 Not Found.
    """
    non_existent_pet_id = 999999999 # A large, unlikely-to-exist ID
    response = requests.get(f"{BASE_URL}/pet/{non_existent_pet_id}")

    assert response.status_code == 404, f"Expected status code 404, got {response.status_code}"
    # The API might return a message for 404, but the problem statement does not define its schema,
    # so just checking the status code is sufficient.

def test_get_pet_by_id_invalid_input():
    """
    Tests retrieving a pet with an invalid (non-integer) ID, expecting a 400 Bad Request.
    """
    invalid_pet_id_string = "abc" # Invalid input as petId must be an integer
    response = requests.get(f"{BASE_URL}/pet/{invalid_pet_id_string}")

    assert response.status_code == 400, f"Expected status code 400, got {response.status_code}"
    # Similar to 404, the problem statement does not define the schema for 400,
    # so checking the status code is sufficient.
