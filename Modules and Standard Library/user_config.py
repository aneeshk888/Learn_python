# Initialize the test_settings dictionary with some default preferences
test_settings = {
    'theme': 'light',
    'language': 'english'
}

def add_setting(settings_dict, key_value_tuple):
    # Unpack and convert both key and value to lowercase
    key, value = key_value_tuple
    key = key.lower()
    value = value.lower()
    
    # Check if the key already exists
    if key in settings_dict:
        return f"Setting '{key}' already exists! Cannot add a new setting with this name."
    
    # Add new key-value pair if it doesn't exist
    settings_dict[key] = value
    return f"Setting '{key}' added with value '{value}' successfully!"


def update_setting(settings_dict, key_value_tuple):
    # Unpack and convert both key and value to lowercase
    key, value = key_value_tuple
    key = key.lower()
    value = value.lower()
    
    # Update the setting if the key exists
    if key in settings_dict:
        settings_dict[key] = value
        return f"Setting '{key}' updated to '{value}' successfully!"
    
    # Return error if the key is missing
    return f"Setting '{key}' does not exist! Cannot update a non-existing setting."


def delete_setting(settings_dict, key):
    # Convert the key to lowercase
    key = key.lower()
    
    # Remove the setting if it exists
    if key in settings_dict:
        del settings_dict[key]
        return f"Setting '{key}' deleted successfully!"
    
    # Return error if the key is missing
    return "Setting not found!"


def view_settings(settings_dict):
    # Check if the dictionary is empty
    if not settings_dict:
        return "No settings available."
    
    # Build the header string
    output = "Current User Settings:\n"
    
    # Capitalise keys and append each key-value pair followed by a newline
    for key, value in settings_dict.items():
        output += f"{key.capitalize()}: {value}\n"
        
    return output
