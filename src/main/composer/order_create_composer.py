from src.models.repositories.order_repository import OrderRepository
from src.models.settings.db_connection_handler import db_connection_handler
from src.controllers.order_create import OrderCreateController
from src.views.order_create_view import OrderCreateView

def order_create_composer():
    conn = db_connection_handler.get_connection()
    repository = OrderRepository(conn)
    controller = OrderCreateController(repository)
    view = OrderCreateView(controller)
    return view