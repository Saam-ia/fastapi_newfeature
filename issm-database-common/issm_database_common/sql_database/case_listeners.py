from sqlalchemy import event


def to_lower_case(value):
    if isinstance(value, str):
        return value.lower()
    return value


def to_pascal_case(value):
    if isinstance(value, str):
        return "".join(word.capitalize() for word in value.split("_"))
    return value


# ORM event listener for converting fields to lower case
def add_case_listener(cls, *fields):
    @event.listens_for(cls, "before_insert")
    @event.listens_for(cls, "before_update")
    def before_insert_update(mapper, connection, target):
        for field in fields:
            value = getattr(target, field)
            setattr(target, field, to_lower_case(value))

    @event.listens_for(cls, "load")
    def receive_load(target, context):
        for field in fields:
            value = getattr(target, field)
            setattr(target, field, to_pascal_case(value))
