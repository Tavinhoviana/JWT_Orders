from src.models.repositories.order_repository import OrderRepository
from src.models.settings.db_connection_handler import db_connection_handler
from src.controllers.order_list import OrderListController
from src.views.order_list_view import OrderListView

def order_list_composer():
    conn = db_connection_handler.get_connection()
    repository = OrderRepository(conn)
    controller = OrderListController(repository)
    view = OrderListView(controller)
    return view
