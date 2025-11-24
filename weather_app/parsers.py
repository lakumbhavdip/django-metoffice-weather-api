
"""
Simple Parser for MetOffice Weather Data

This file contains a simple class that:
1. Fetches weather data from UK MetOffice website
2. Parses the text data into Python dictionaries
3. Saves the data to our database

Think of it like this:
- MetOffice website has text files with weather data
- We download those files
- We read them and extract the numbers
- We save those numbers to our database
"""

import requests
from .models import WeatherParameter, Region, WeatherData, DataFetchLog


class MetOfficeParser:
    """
    This class handles fetching and parsing weather data from MetOffice.
    
    How it works:
    1. fetch_data() - Downloads the data file from MetOffice website
    2. parse_data() - Reads the file and extracts weather values
    3. save_to_database() - Saves the extracted data to our database
    4. fetch_and_save() - Does all three steps together
    """
    
    # Base URL where MetOffice stores their data files
    BASE_URL = 'https://www.metoffice.gov.uk/pub/data/weather/uk/climate/datasets'
    
    def __init__(self):
        """Initialize the parser - just sets up a requests session"""
        self.session = requests.Session()
        # Set a user agent so MetOffice knows we're a browser
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'
        })
    
    def fetch_data(self, parameter_code, region_code='UK', date_type='date'):
        """
        Step 1: Download the data file from MetOffice website
        
        Example:
        - parameter_code = "Tmax" (Maximum Temperature)
        - region_code = "UK"
        - This creates URL: .../Tmax/date/UK.txt
        
        Returns: The text content of the file, or None if failed
        """
        # Build the URL
        url = f"{self.BASE_URL}/{parameter_code}/{date_type}/{region_code}.txt"
        
        try:
            # Download the file
            response = self.session.get(url, timeout=30)
            response.raise_for_status()  # Raise error if download failed
            return response.text  # Return the text content
        except Exception as e:
            print(f"Error downloading from {url}: {e}")
            return None
    
    def parse_data(self, raw_data, parameter_code, region_code):
        """
        Step 2: Parse the text file and extract weather values
        
        The MetOffice file looks like this:
        year  jan  feb  mar  apr  may  jun  jul  aug  sep  oct  nov  dec
        1884  6.5  7.2  8.1  9.5  12.3 15.2 17.1 16.8 14.5 11.2 8.5  6.8
        
        We need to extract:
        - Year: 1884
        - Month: jan=1, feb=2, etc.
        - Value: 6.5, 7.2, etc.
        
        Returns: List of dictionaries with parsed data
        """
        if not raw_data:
            return []
        
        # Split the file into lines
        lines = raw_data.strip().split('\n')
        parsed_data = []
        
        # Find the header line (contains "year", "jan", "feb", etc.)
        header_line_idx = None
        for idx, line in enumerate(lines):
            line_lower = line.lower()
            if 'year' in line_lower and ('jan' in line_lower or 'january' in line_lower):
                header_line_idx = idx
                break
        
        if header_line_idx is None:
            return []  # Couldn't find header
        
        # Extract month names from header
        header_line = lines[header_line_idx].lower()
        month_names = ['jan', 'feb', 'mar', 'apr', 'may', 'jun', 
                      'jul', 'aug', 'sep', 'oct', 'nov', 'dec']
        months_found = []
        for month in month_names:
            if month in header_line:
                months_found.append(month)
        
        # Now parse each data line
        for line in lines[header_line_idx + 1:]:
            line = line.strip()
            
            # Skip empty lines or comments
            if not line or line.startswith('#') or 'year' in line.lower():
                continue
            
            # Split line by whitespace
            parts = line.split()
            if len(parts) < 2:
                continue
            
            try:
                # First part is the year
                year = int(parts[0])
                
                # Next parts are monthly values
                for idx, month_name in enumerate(months_found):
                    if idx + 1 < len(parts):
                        value_str = parts[idx + 1]
                        
                        # Handle missing values (marked as '---' or empty)
                        if value_str in ['---', '--', '-', '']:
                            value = None
                        else:
                            try:
                                value = float(value_str)
                            except ValueError:
                                value = None
                        
                        # Add to our list
                        parsed_data.append({
                            'year': year,
                            'month': idx + 1,  # January=1, February=2, etc.
                            'value': value,
                            'parameter_code': parameter_code,
                            'region_code': region_code,
                        })
                
                # Check for annual value (usually the last column)
                if len(parts) > len(months_found) + 1:
                    annual_value_str = parts[-1]
                    if annual_value_str not in ['---', '--', '-', '']:
                        try:
                            annual_value = float(annual_value_str)
                            parsed_data.append({
                                'year': year,
                                'month': None,  # No month for annual data
                                'value': annual_value,
                                'parameter_code': parameter_code,
                                'region_code': region_code,
                                'is_annual': True,
                            })
                        except ValueError:
                            pass
                            
            except (ValueError, IndexError):
                # Skip lines that can't be parsed
                continue
        
        return parsed_data
    
    def save_to_database(self, parsed_data):
        """
        Step 3: Save the parsed data to our database
        
        For each record:
        1. Get or create the Parameter (e.g., "Tmax")
        2. Get or create the Region (e.g., "UK")
        3. Save the weather data
        
        Returns: Dictionary with statistics (how many created, updated, errors)
        """
        if not parsed_data:
            return {'created': 0, 'updated': 0, 'errors': 0}
        
        # Get parameter and region from first record
        first_record = parsed_data[0]
        parameter_code = first_record['parameter_code']
        region_code = first_record['region_code']
        
        # Get or create Parameter (e.g., "Tmax")
        parameter, _ = WeatherParameter.objects.get_or_create(
            code=parameter_code,
            defaults={
                'name': parameter_code,
                'unit': '°C' if 'T' in parameter_code else 'mm'  # Temperature or Rainfall
            }
        )
        
        # Get or create Region (e.g., "UK")
        region, _ = Region.objects.get_or_create(
            code=region_code,
            defaults={'name': region_code}
        )
        
        # Now save each weather record
        created = 0
        updated = 0
        errors = 0
        
        for record in parsed_data:
            try:
                # Try to get existing record, or create new one
                weather_data, was_created = WeatherData.objects.update_or_create(
                    parameter=parameter,
                    region=region,
                    year=record['year'],
                    month=record.get('month'),
                    defaults={
                        'value': record.get('value'),
                        'is_annual': record.get('is_annual', False),
                    }
                )
                
                if was_created:
                    created += 1
                else:
                    updated += 1
                    
            except Exception as e:
                errors += 1
                print(f"Error saving record {record}: {e}")
        
        return {
            'created': created,
            'updated': updated,
            'errors': errors,
            'parameter_code': parameter_code,
            'region_code': region_code,
        }
    
    def fetch_and_save(self, parameter_code, region_code='UK', date_type='date'):
        """
        Main method: Does all three steps together
        
        1. Fetch data from MetOffice
        2. Parse the data
        3. Save to database
        4. Log the operation
        
        This is the method you call from your code!
        
        Example:
            parser = MetOfficeParser()
            result = parser.fetch_and_save('Tmax', 'UK')
            # result = {'success': True, 'records_created': 1500, ...}
        """
        # Step 1: Fetch
        raw_data = self.fetch_data(parameter_code, region_code, date_type)
        
        if raw_data is None:
            # Log failure
            DataFetchLog.objects.create(
                parameter_code=parameter_code,
                region_code=region_code,
                status='failed',
                records_created=0,
                error_message='Failed to fetch data from MetOffice'
            )
            return {'success': False, 'error': 'Failed to fetch data'}
        
        # Step 2: Parse
        parsed_data = self.parse_data(raw_data, parameter_code, region_code)
        
        if not parsed_data:
            # Log failure
            DataFetchLog.objects.create(
                parameter_code=parameter_code,
                region_code=region_code,
                status='failed',
                records_created=0,
                error_message='No data parsed from response'
            )
            return {'success': False, 'error': 'No data parsed'}
        
        # Step 3: Save
        save_stats = self.save_to_database(parsed_data)
        
        # Step 4: Log the operation
        status = 'success' if save_stats['errors'] == 0 else 'partial'
        DataFetchLog.objects.create(
            parameter_code=parameter_code,
            region_code=region_code,
            status=status,
            records_created=save_stats['created'],
            error_message=f"Errors: {save_stats['errors']}" if save_stats['errors'] > 0 else ''
        )
        
        # Return success result
        return {
            'success': True,
            'records_created': save_stats['created'],
            'records_updated': save_stats['updated'],
            'errors': save_stats['errors'],
        }
