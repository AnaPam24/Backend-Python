import datetime

from cronosv2.utils.custom_response import CustomResponse
from django.conf import settings
from django.db import transaction
from django.http import Http404
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from ..models import TmpExportSae
from ..scripts import cronos_query
from ..scripts import json_manager
from ..scripts.aspel_sae_query import AspelSaeQuery
from ..serializers.tmp_export_sae import TmpExportSaeGetSerializer, TmpExportSaePutSerializer
from rest_framework.exceptions import ValidationError


class TmpExportSaeAPIView(APIView):
    """
    Class-based for api: Generic GET and POST actions
    """

    permission_classes = [IsAuthenticated]

    def get(self, request, format=None, *args, **kwargs):
        """
        Gets all objects of this UserType model
        """
        tmp_export_sae = TmpExportSae.objects.all()
        serializer = TmpExportSaeGetSerializer(tmp_export_sae, many=True)
        response = CustomResponse(data=serializer.data, status_code=status.HTTP_200_OK)
        return response.json()

    def post(self, request, format=None):
        """
        Create a new UserType item
        """
        serializer = TmpExportSaeGetSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class TmpExportSaeOrdersArrAPIView(APIView):
    """

    """
    permission_classes = [IsAuthenticated]

    @staticmethod
    def create_item_attributes(part_type, item):
        """

        Args:
            part_type:
            item:

        Returns:

        """
        # Get model description for this item
        model_description = ''
        if 'model' in item:
            model_description = item['model']
        elif part_type.find('|Cortineros') != -1:
            model_description = item['cortinero'].capitalize()

        # Get part prices
        subtotal = (float(item['qty']) * float(item['special_price'])) / (1 + settings.IVA)
        iva = subtotal * settings.IVA
        total = subtotal + iva

        return [
            {
                'sku': item['sku'],
                'description': item['color'] if 'color' in item else '',
                'sae_code': '',
                'comment': '',
                'quantity': float(item['qty']),
                'width': float(item['width']),
                'height': float(item['height']),
                'model': model_description,
                'subtotal': round(subtotal, settings.DECIMAL_PRECISION),
                'iva': round(iva, settings.DECIMAL_PRECISION),
                'total': round(total, settings.DECIMAL_PRECISION),
                'unit': item['avgunitsize'] if 'avgunitsize' in item else 'N/A'
            }
        ], total

    @staticmethod
    def create_client_info(clients, order):
        """

        Args:
            clients:
            order:

        Returns:

        """
        substring = order['d']['client_name']
        if substring.find('Homedepot') != -1:
            substring = 'HOME DEPOT'
        elif substring.find('Liverpool') != -1:
            substring = 'LIVERPOOL'
        elif substring.find('Sears') != -1:
            substring = 'SEARS'
        elif substring.find('Placio de Hierro'):
            substring = 'PALACIO DE HIERRO'

        client = []
        [client.append(item) for item in clients if str(item['nombre']).find(substring) != -1]

        return {
            'rfc': list(dict.fromkeys([c['rfc'] for c in client])),
            'sae_client_id': list(dict.fromkeys([c['clave'] for c in client])),
            'real_name': list(dict.fromkeys([c['nombre'] for c in client])),
            'client_search_string': substring
        }

    @staticmethod
    def create_hd_referrals(order):
        """

        Args:
            order:

        Returns:

        """
        return {
            'hd': {
                'sales_referrals': {
                    'condition': order['d']['distributor_id'],
                    'street': order['d']['gap'],
                    'population': str(order['d']['client_name']).replace('Homedepot', 'HD'),
                    'suborder': order['d']['gap'],
                    'order_c': str(order['d']['distributor_id']).replace('-', ' ')
                }
            }
        }

    def orders_list(self):
        """
        Gets all objects of this UserType model
        """
        final_list = []

        # Get all cronos order to proces
        all_required_orders = cronos_query.extract_orders()

        # Get all my clients info
        aspel_query_class = AspelSaeQuery()
        all_my_clients = aspel_query_class.all_my_clients()

        for order in all_required_orders:
            # Order string id (id mongo object)
            order_id_object = json_manager.parse_json(order['_id'])
            # List of op's linked to this order
            ops_in_order = cronos_query.order_ops(order['d']['gap'])
            list_op_ids = [str(op['_id']) for op in ops_in_order]
            # Order subtotal
            order_subtotal = round(float(order['d']['subtotal']), settings.DECIMAL_PRECISION)
            order_iva = round(order_subtotal * float(settings.IVA), settings.DECIMAL_PRECISION)
            order_total = round(order_subtotal + order_iva, settings.DECIMAL_PRECISION)

            final_result = {
                'order_mongo_id': order_id_object['$oid'],
                'gap': order['d']['gap'],
                'rfc': [],
                'sae_client_id': [],
                'folio': None,
                'op_id': list_op_ids,
                'date': order['d']['date_register'].isoformat(),
                'expiration_date': order['d']['deliver_date'].isoformat(),
                'client_id': order['a']['id_client'],
                'client_name': order['d']['client_name'],
                'parts': {},
                'subtotal': order_subtotal,
                'iva': order_iva,
                'total': order_total,
                'payment_method': None,
                'account_number': None,
                'comment_op': None,
                'invoiced_at': None,
                'gap_date': order['d']['date_register'].isoformat(),
                'deliver_date': order['d']['deliver_date'].isoformat(),
                'production_date': order['d']['production_date'].isoformat(),
                'order_file': order['d']['distributor_id'],
                'purchase_order': order['d']['purchase_order_file'],
                'gabin_provider_id': None,
                'corrected_pdf_info': False
            }

            # Order parts
            total = 0
            for part_type, part in order['pt'].items():
                final_result['parts'].update({str(part_type): []})
                for list_idx, list_items in enumerate(part):
                    for part_idx, item in enumerate(list_items):
                        item_attributes, total = self.create_item_attributes(part_type, item)
                        final_result['parts'][str(part_type)].append(item_attributes)

            # Client info
            final_result.update(self.create_client_info(all_my_clients, order))

            # If this order already was exported
            final_result['exported'] = None if len(final_result['sae_client_id']) > 1 else final_result['sae_client_id'][0]

            # Code specific to HOMEDEPOT (referrals)
            final_result.update(self.create_hd_referrals(order)) if order['d']['client_name'].find('Homedepot') != -1 else None

            # Add this dict to final result list
            final_list.append(final_result)

        return final_list

    @transaction.atomic
    def save_orders_list(self):
        """

        Args:
            data:

        Returns:

        """
        all_my_orders = self.orders_list()
        saved_orders = []

        # Save multiple rows at once
        with transaction.atomic():
            for order in all_my_orders:
                serializer = TmpExportSaeGetSerializer(data=order)
                if serializer.is_valid():
                    serializer.save()
                    saved_orders.append(serializer.data)
                else:
                    # Already exists this id
                    if 'order_mongo_id' in serializer.errors:
                        continue
                    # Other validation errors
                    raise ValidationError(serializer.errors)

        return saved_orders

    def post(self, request, format=None):
        """
        Create a new UserProfile item

        Args:
            request ():
            format (, optional):

        Returns:

        Raises:

        """
        all_orders = self.save_orders_list()
        response = CustomResponse(data=all_orders, status_code=status.HTTP_201_CREATED)
        return response.json()

    def get(self, request, format=None, *args, **kwargs):
        """

        Args:
            request:
            format:
            *args:
            **kwargs:

        Returns:

        """
        list_orders = self.orders_list()
        response = CustomResponse(data=list_orders, status_code=status.HTTP_200_OK)
        return response.json()


class TmpExportSaeAPIViewDetail(APIView):
    """
    Class-based for api: Other CRUD actions
    """

    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        """
        Get an object with this pk
        """
        try:
            return TmpExportSae.objects.get(pk=pk)
        except TmpExportSae.DoesNotExist:
            raise Http404

    def get(self, request, pk, format=None):
        """
        Get data from the object with this pk
        """
        tmp_export_sae = self.get_object(pk)
        serializer = TmpExportSaeGetSerializer(tmp_export_sae)

        return Response(serializer.data)

    def put(self, request, pk, format=None):
        """
        Update one UserType item
        """
        tmp_export_sae = self.get_object(pk)
        serializer = TmpExportSaePutSerializer(tmp_export_sae, data=request.data)
        if serializer.is_valid():
            serializer.save()
            response = CustomResponse(data=serializer.data, status_code=status.HTTP_200_OK)
        else:
            response = CustomResponse(data=serializer.errors, status_code=status.HTTP_400_BAD_REQUEST)

        return response.json()

    def delete(self, request, pk, format=None):
        """
        Delete (softDelete) of this UserType item
        """
        tmp_export_sae = self.get_object(pk)
        tmp_export_sae.soft_delete()

        return Response(status=status.HTTP_204_NO_CONTENT)
