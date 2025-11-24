"""
Django management command to fetch weather data from MetOffice
"""
from django.core.management.base import BaseCommand
from weather_app.parsers import MetOfficeParser


class Command(BaseCommand):
    help = 'Fetch weather data from UK MetOffice and save to database'

    def add_arguments(self, parser):
        parser.add_argument(
            '--parameter',
            type=str,
            required=True,
            help='Weather parameter code (e.g., Tmax, Tmin, Rainfall)',
        )
        parser.add_argument(
            '--region',
            type=str,
            default='UK',
            help='Region code (e.g., UK, England, Scotland). Default: UK',
        )
        parser.add_argument(
            '--date-type',
            type=str,
            default='date',
            choices=['date', 'ranked'],
            help='Date type format. Default: date',
        )

    def handle(self, *args, **options):
        parameter_code = options['parameter']
        region_code = options['region']
        date_type = options['date_type']

        self.stdout.write(
            self.style.SUCCESS(
                f'Fetching {parameter_code} data for {region_code}...'
            )
        )

        parser = MetOfficeParser()
        result = parser.fetch_and_save(parameter_code, region_code, date_type)

        if result['success']:
            self.stdout.write(
                self.style.SUCCESS(
                    f"✓ Successfully fetched and saved data!\n"
                    f"  Records created: {result['records_created']}\n"
                    f"  Records updated: {result['records_updated']}\n"
                    f"  Errors: {result['errors']}"
                )
            )
        else:
            self.stdout.write(
                self.style.ERROR(
                    f"✗ Failed to fetch data: {result.get('error', 'Unknown error')}"
                )
            )

