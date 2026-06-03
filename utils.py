from datetime import datetime, timezone

from models import Item


def create_item(item_id: int) -> Item:
    """Create a sample item with a consistent schema."""
    return Item(
        id=item_id,
        name=f"Sample Item {item_id}",
        value=item_id * 100,
    )


def get_timestamp() -> str:
    """Return the current UTC timestamp in ISO 8601 format."""
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
