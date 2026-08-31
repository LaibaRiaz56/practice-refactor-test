def validate_user_input(user_record):
    if 'id' not in user_record or not isinstance(user_record['id'], int):
        return 'Error: Invalid ID'
    if 'name' not in user_record or len(user_record['name']) == 0:
        return 'Error: Missing name'
    return None

def format_output_string(user_record):
    user_record['name'] = user_record['name'].strip().title()
    return f"User {user_record['id']}: {user_record['name']}"

def process_user_data(user_record):
    validation_error = validate_user_input(user_record)
    if validation_error:
        return validation_error
    return format_output_string(user_record)``# practice note
