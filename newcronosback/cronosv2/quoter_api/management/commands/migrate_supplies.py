from bson import ObjectId
from django.core.management.base import BaseCommand, CommandError

from ...models import (CatComponents, CatSupply, CatProductHomedepotCurtainHeadbands, CatProductHomedepotCurtainrods,
                       CatProductHomedepotFabricsByTable, CatProductPaldiFrabicsByTable, CatProductWolkenCovers,
                       CatProductWolkenCurtainHeadbands, CatProductWolkenCurtainrods, CatProductWolkenCurtains,
                       CatProductWolkenFabricsByTable, CatProductGabinAwnings, CatProductGabinFabricsByTable)
from django.db import transaction, DatabaseError
from erp_api.models import PriceListSupplies


class Command(BaseCommand):
    """

    """
    help = 'Create a new great structure for all supplies'

    WAREHOUSE_COMPONENTS = {'MP': 0, 'PT': 0, 'P': 0, 'DESC': 0, 'DEV': 0, 'TRANS0': 0, 'AP': 0}

    QUOTER_LINES = {'gabin': 'Gabin', 'wolken': 'Wolken', 'homedepot': 'Homedepot', 'solar': 'Solar', 'paldi': 'Paldi'}

    QUOTER_BASIC_SUPLLY_CATEGORIES = {
        'curtain': 'Curtain',
        'blind': 'Blind',
        'awning': 'Awning',
        'curtain_headband': 'Curtain headband',
        'fabric': 'Fabric',
        'curtain_rod': 'Curtain rod',
        'cover': 'Cover'

    }

    def add_arguments(self, parser):
        """

        Args:
            parser:

        Returns:

        """
        pass

    def create_supply_basic_info_dict(self):
        """

        Returns:

        """

        return {
            'avg_unit': CatSupply.CatSupplyAvg.TABLE,
            'component_code': 'N/A',
            'component_name': 'N/A',
            'warehouse_init': CatSupply.CatSupplyWarehouse.RAW_MATERIAL,
            'properties_inv': {},
            'warehouse': self.WAREHOUSE_COMPONENTS,
            'min_stock': float(250),
            'max_stock': float(100000),
            'properties': {},
            'properties_sales': {},
            'lines_data': {},
            'providers': [],
            'type': 0,
            'base_price': float(0),
            'tariff_fraction': float(0),
            'purchase_min_qty': float(0),
            'img': ''
        }

    def create_basic_supplies(self, model, line, product):
        """

        Args:
            supply_basic_info:
            model:
            line:
            product:

        Returns:

        """
        supply_basic_info = self.create_supply_basic_info_dict()
        all_this_type_components = model.objects.all()
        for component in all_this_type_components:
            CatSupply.objects.create(
                **supply_basic_info,
                table_prices={
                    'collection_name': component._meta.collection,
                    'collection_id': component._id,
                    'line': line,
                    'product': product,
                    'models': component.models,
                    'product_types': component.product_types,
                    'product_codes': [],
                    'features': [],
                    'prices': component.prices
                }
            )

    def create_type_two_supplies(self, model, line, product):
        """

        Args:
            supply_basic_info:
            model:
            line:
            product:

        Returns:

        """
        supply_basic_info = self.create_supply_basic_info_dict()
        all_this_type_components = model.objects.all()
        for component in all_this_type_components:
            CatSupply.objects.create(
                **supply_basic_info,
                table_prices={
                    'collection_name': component._meta.collection,
                    'collection_id': component._id,
                    'line': line,
                    'product': product,
                    'models': component.type[0]['base_prices']['fabrics'][0]['models'],
                    'product_types': [f"{component.type[0]['name']} {supply_model}" for supply_model in component.type[0]['model']],
                    'product_codes': [],
                    'features': [],
                    'prices': component.type[0]['base_prices']['fabrics'][0]['prices']
                }
            )

    def create_type_three_supplies(self, model, line, product):
        """

        Args:
            supply_basic_info:
            model:
            line:
            product:

        Returns:

        """
        supply_basic_info = self.create_supply_basic_info_dict()
        all_this_type_components = model.objects.all()
        for component in all_this_type_components:
            CatSupply.objects.create(
                **supply_basic_info,
                table_prices={
                    'collection_name': component._meta.collection,
                    'collection_id': component._id,
                    'line': line,
                    'product': product,
                    'models': [f"{component.type[0]['subproduct']} {supply}" for supply in component.type[0]['model']],
                    'product_types': component.type[0]['product'],
                    'product_codes': component.type[0]['base_prices']['fabrics'][0]['models'],
                    'features': [],
                    'prices': component.type[0]['base_prices']['fabrics'][0]['prices']
                }
            )

    def create_awnings_supplies(self, model, line, product):
        """

        Args:
            supply_basic_info:
            model:
            line:
            product:

        Returns:

        """
        supply_basic_info = self.create_supply_basic_info_dict()
        all_this_type_components = model.objects.all()
        for component in all_this_type_components:
            CatSupply.objects.create(
                **supply_basic_info,
                table_prices={
                    'collection_name': component._meta.collection,
                    'collection_id': component._id,
                    'line': line,
                    'product': product,
                    'models': component.model,
                    'product_types': f"{product} {component.name} {component.model}",
                    'product_codes': [],
                    'features': component.features,
                    'prices': component.base_prices
                }
            )

    @transaction.atomic
    def handle(self, *args, **options):
        """

        Args:
            *args:
            **options:

        Returns:

        """
        with transaction.atomic():
            try:
                # Migrate normal components [OK]
                all_last_components = CatComponents.objects.all()
                for component in all_last_components:
                    CatSupply.objects.create(
                        avg_unit=component.avg_unit,
                        component_code=component.component_code,
                        component_name=component.component_name,
                        warehouse_init=component.warehouse_init,
                        properties_inv=component.properties_inv,
                        warehouse=component.warehouse,
                        min_stock=float(component.min_stock),
                        max_stock=float(component.max_stock),
                        properties=component.properties,
                        properties_sales=component.properties_sales,
                        lines_data=dict(component.lines_data),
                        providers=component.providers,
                        type=component.type if isinstance(component.type, int) else 0,
                        base_price=float(component.base_price),
                        tariff_fraction=float(component.tariff_fraction),
                        purchase_min_qty=float(component.purchase_min_qty),
                        img=component.img,
                        table_prices={}
                    )

                # Migrate table-components [models, product_types, prices]
                self.create_basic_supplies(CatProductHomedepotCurtainHeadbands, self.QUOTER_LINES['homedepot'],
                                           self.QUOTER_BASIC_SUPLLY_CATEGORIES['curtain_headband'])
                self.create_basic_supplies(CatProductHomedepotFabricsByTable, self.QUOTER_LINES['homedepot'],
                                           self.QUOTER_BASIC_SUPLLY_CATEGORIES['fabric'])
                self.create_basic_supplies(CatProductPaldiFrabicsByTable, self.QUOTER_LINES['paldi'],
                                           self.QUOTER_BASIC_SUPLLY_CATEGORIES['fabric'])
                self.create_basic_supplies(CatProductWolkenCurtainHeadbands, self.QUOTER_LINES['wolken'],
                                           self.QUOTER_BASIC_SUPLLY_CATEGORIES['curtain_headband'])
                self.create_basic_supplies(CatProductWolkenFabricsByTable, self.QUOTER_LINES['wolken'],
                                           self.QUOTER_BASIC_SUPLLY_CATEGORIES['fabric'])
                self.create_basic_supplies(CatProductGabinFabricsByTable, self.QUOTER_LINES['gabin'],
                                           self.QUOTER_BASIC_SUPLLY_CATEGORIES['fabric'])

                # Migrate table-components [type: name, model, base_prices]
                self.create_type_two_supplies(CatProductHomedepotCurtainrods, self.QUOTER_LINES['homedepot'],
                                              self.QUOTER_BASIC_SUPLLY_CATEGORIES['curtain_rod'])
                self.create_type_two_supplies(CatProductWolkenCurtainrods, self.QUOTER_LINES['wolken'],
                                              self.QUOTER_BASIC_SUPLLY_CATEGORIES['curtain_rod'])
                self.create_type_two_supplies(CatProductWolkenCurtains, self.QUOTER_LINES['wolken'],
                                              self.QUOTER_BASIC_SUPLLY_CATEGORIES['curtain'])

                # Migrate table-components [type: product, subproduct, model, base_prices]
                self.create_type_three_supplies(CatProductWolkenCovers, self.QUOTER_LINES['wolken'],
                                                self.QUOTER_BASIC_SUPLLY_CATEGORIES['cover'])

                # Migrate table-components [name, model, features, base_prices]
                self.create_awnings_supplies(CatProductGabinAwnings, self.QUOTER_LINES['gabin'],
                                             self.QUOTER_BASIC_SUPLLY_CATEGORIES['awning'])

            except DatabaseError as db_err:
                raise CommandError(f'Database error on migration :( {db_err.__str__}')
            except Exception as ex:
                raise CommandError(f'Generic error on migration :( {str(ex)}')
            else:
                # Link initial products with BASE price-list
                all_new_products = CatSupply.objects.all()
                for product in all_new_products:
                    PriceListSupplies.objects.create(price_list_id=1, product_id=product._id)

                self.stdout.write(self.style.SUCCESS('Successfully migrated all components to new structure :)'))
