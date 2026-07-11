from marshmallow import (
    Schema,
    fields,
    validate,
    validates,
    ValidationError,
)


class RegisterSchema(Schema):
    username = fields.Str(
        required=True,
        error_messages={
            "required": "Username is required."
        },
        validate=[
            validate.Length(
                min=3,
                max=80,
                error="Username must be between 3 and 80 characters."
            ),
            validate.Regexp(
                r"^[A-Za-z0-9_]+$",
                error="Username may contain only letters, numbers, and underscores."
            ),
        ],
    )

    email = fields.Email(
        required=True,
        error_messages={
            "required": "Email is required.",
            "invalid": "Please enter a valid email address."
        },
    )

    password = fields.Str(
        required=True,
        error_messages={
            "required": "Password is required."
        },
        validate=validate.Length(
            min=8,
            error="Password must be at least 8 characters long."
        ),
    )

    @validates("username")
    def validate_username(self, value, **kwargs):
        if not value.strip():
            raise ValidationError("Username cannot be empty or contain only spaces.")


class LoginSchema(Schema):
    email = fields.Email(
        required=True,
        error_messages={
            "required": "Email is required.",
            "invalid": "Please enter a valid email address."
        },
    )

    password = fields.Str(
        required=True,
        error_messages={
            "required": "Password is required."
        },
    )