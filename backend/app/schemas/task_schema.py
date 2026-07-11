from marshmallow import (
    Schema,
    fields,
    validate,
    validates,
    ValidationError,
)


class TaskSchema(Schema):
    id = fields.Int(dump_only=True)

    title = fields.Str(
        required=True,
        error_messages={
            "required": "Task title is required."
        },
        validate=validate.Length(
            min=1,
            max=150,
            error="Title must be between 1 and 150 characters."
        ),
    )

    description = fields.Str(
        validate=validate.Length(
            max=500,
            error="Description cannot exceed 500 characters."
        )
    )

    completed = fields.Bool(load_default=False)

    created_at = fields.DateTime(dump_only=True)

    @validates("title")
    def validate_title(self, value, **kwargs):
        if not value.strip():
            raise ValidationError("Task title cannot be empty or contain only spaces.")