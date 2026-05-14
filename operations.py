import json
import requests
from connectors.core.connector import get_logger, ConnectorError

logger = get_logger('ivanti-service-manager')

error_msgs = {
    400: 'Bad/Invalid Request',
    401: 'Unauthorized: Invalid credentials provided failed to authorize',
    403: 'Access Denied',
    404: 'Not Found',
    500: 'Internal Server Error',
    503: 'Service Unavailable',
    'time_out': 'The request timed out while trying to connect to the remote server',
    'ssl_error': 'SSL certificate validation failed'
}


class Ivanti(object):
    def __init__(self, config, *args, **kwargs):
        self.server_url = config.get('server_url')
        self.api_key = config.get('token')

        url = config.get('server_url').strip('/')
        if not url.startswith('https://') and not url.startswith('http://'):
            self.url = 'https://{0}/'.format(url)
        else:
            self.url = url + '/'
        self.ssl_verify = config.get('verify_ssl')

    def make_rest_call(self, method, url, data=None, params=None):
        try:
            endpoint = '{0}/api/odata/businessobject/{1}'.format(
                self.server_url, url)
            logger.debug("Endpoint URL: {0}".format(endpoint))

            headers = {'Accept': 'application/json', 'Content-Type': "application/json",
                       'Authorization': f"rest_api_key={self.api_key}"}
            response = requests.request(
                method,
                endpoint,
                headers=headers,
                verify=self.ssl_verify,
                data=data,
                params=params
            )

            if response.ok:
                if response.status_code == 204:
                    return {"status": "success", "message": "No content returned"}
                return response.json()
            else:
                if error_msgs.get(response.status_code):
                    logger.error("{0}".format(
                        error_msgs.get(response.status_code, '')))
                    raise ConnectorError("{0}".format(
                        error_msgs.get(response.status_code, '')))
                else:
                    response = json.loads(response.text)
                    logger.error(response)
                    raise ConnectorError(response)
        except requests.exceptions.SSLError:
            raise ConnectorError('SSL certificate validation failed')
        except requests.exceptions.ConnectTimeout:
            raise ConnectorError(
                'The request timed out while trying to connect to the server')
        except requests.exceptions.ReadTimeout:
            raise ConnectorError(
                'The server did not send any data in the allotted amount of time')
        except Exception as err:
            raise ConnectorError(str(err))


def build_payload(payload):
    payload = {k: v for k, v in payload.items() if v not in (None, "")}
    return payload


def get_caller_requested_for_employee(config, params):
    try:
        ivanti = Ivanti(config)
        display_name = params.get("displayName")
        url = "Employees"
        query_params = {
            "$filter": f"DisplayName eq '{display_name}'",
            "$select": "DisplayName,RecId"
        }
        response = ivanti.make_rest_call(
            method='GET', url=url, params=query_params)
        if response:
            return response
    except Exception as err:
        logger.exception(str(err))
        raise ConnectorError(str(err))


def get_all_employees(config, params):
    try:
        ivanti = Ivanti(config)
        url = "Employees"
        query_params = {
            "$select": "DisplayName,RecId"
        }
        response = ivanti.make_rest_call(
            method='GET', url=url, params=query_params)

        if response:
            return response
    except Exception as err:
        logger.exception(str(err))
        raise ConnectorError(str(err))


def get_urgency(config, params):
    try:
        ivanti = Ivanti(config)
        urgency = params.get("urgency")
        url = "Urgencys"
        query_params = {
            "$filter": f"Urgency eq '{urgency}'",
            "$select": "Urgency,RecId"
        }
        response = ivanti.make_rest_call(
            method='GET', url=url, params=query_params)
        if response:
            return response
    except Exception as err:
        logger.exception(str(err))
        raise ConnectorError(str(err))


def get_all_urgency_values(config, params):
    try:
        ivanti = Ivanti(config)
        url = "Urgencys"
        query_params = {
            "$select": "Urgency,RecId"
        }
        response = ivanti.make_rest_call(
            method='GET', url=url, params=query_params)
        if response:
            return response
    except Exception as err:
        logger.exception(str(err))
        raise ConnectorError(str(err))


def get_impact(config, params):
    try:
        ivanti = Ivanti(config)
        impact = params.get("impact")
        url = "Impacts"
        query_params = {
            "$filter": f"Impact eq '{impact}'",
            "$select": "Impact,RecId"
        }
        response = ivanti.make_rest_call(
            method='GET', url=url, params=query_params)
        if response:
            return response
    except Exception as err:
        logger.exception(str(err))
        raise ConnectorError(str(err))


def get_all_impact_values(config, params):
    try:
        ivanti = Ivanti(config)

        url = "Impacts"
        query_params = {
            "$select": "Impact,RecId"
        }
        response = ivanti.make_rest_call(
            method='GET', url=url, params=query_params)
        if response:
            return response
    except Exception as err:
        logger.exception(str(err))
        raise ConnectorError(str(err))


def get_service(config, params):
    try:
        ivanti = Ivanti(config)
        service = params.get("service")
        url = "CI__Services"
        query_params = {
            "$filter": f"Name eq '{service}'",
            "$select": "Name,RecId"
        }
        response = ivanti.make_rest_call(
            method='GET', url=url, params=query_params)
        if response:
            return response
    except Exception as err:
        logger.exception(str(err))
        raise ConnectorError(str(err))


def get_all_service_values(config, params):
    try:
        ivanti = Ivanti(config)
        url = "CI__Services"
        query_params = {
            "$select": "Name,RecId"
        }
        response = ivanti.make_rest_call(
            method='GET', url=url, params=query_params)
        if response:
            return response
    except Exception as err:
        logger.exception(str(err))
        raise ConnectorError(str(err))


def get_category(config, params):
    try:
        ivanti = Ivanti(config)
        url = "Categorys"

        service = params.get("service")
        category = params.get("category")

        query_params = {
            "$filter": f"Category eq '{category}' and Service eq '{service}'",
            "$select": "Category,RecId"
        }
        response = ivanti.make_rest_call(method='GET', url=url, params=query_params)
        if response:
            return response
    except Exception as err:
        logger.exception(str(err))
        raise ConnectorError(str(err))


def get_all_category_values(config, params):
    try:
        ivanti = Ivanti(config)
        url = "Categorys"

        query_params = {
            "$select": "Category,Service,RecId"
        }
        response = ivanti.make_rest_call(method='GET', url=url, params=query_params)
        if response:
            return response
    except Exception as err:
        logger.exception(str(err))
        raise ConnectorError(str(err))


def get_subcategory(config, params):
    try:
        ivanti = Ivanti(config)
        url = "U_Subcategorys"

        subcategory = params.get("subcategory")
        service = params.get("service")
        category = params.get("category")

        query_params = {
            "$filter": f"SubCategory eq '{subcategory}' and Service eq '{service}' and Category eq '{category}'",
            "$select": "SubCategory,RecId"
        }
        response = ivanti.make_rest_call(method='GET', url=url, params=query_params)
        if response:
            return response
    except Exception as err:
        logger.exception(str(err))
        raise ConnectorError(str(err))


def get_all_subcategory_values(config, params):
    try:
        ivanti = Ivanti(config)
        url = "U_Subcategorys"

        query_params = {
            "$select": "SubCategory,RecId"
        }
        response = ivanti.make_rest_call(method='GET', url=url, params=query_params)
        if response:
            return response
    except Exception as err:
        logger.exception(str(err))
        raise ConnectorError(str(err))


def get_incident_type(config, params):
    try:
        ivanti = Ivanti(config)
        url = "U_IncidentTypes"

        incident_type = params.get("incident_type")

        query_params = {
            "$filter": f"U_IncidentType eq '{incident_type}'",
            "$select": "U_IncidentType,RecId"
        }
        response = ivanti.make_rest_call(method='GET', url=url, params=query_params)
        if response:
            return response
    except Exception as err:
        logger.exception(str(err))
        raise ConnectorError(str(err))


def get_all_incident_type_values(config, params):
    try:
        ivanti = Ivanti(config)
        url = "U_IncidentTypes"

        query_params = {
            "$select": "U_IncidentType,RecId"
        }
        response = ivanti.make_rest_call(method='GET', url=url, params=query_params)
        if response:
            return response
    except Exception as err:
        logger.exception(str(err))
        raise ConnectorError(str(err))


def get_support_group(config, params):
    try:
        ivanti = Ivanti(config)
        url = "StandardUserTeams"

        team = params.get("team")

        query_params = {
            "$filter": f"Team eq '{team}'",
            "$select": "Team,RecId"
        }
        response = ivanti.make_rest_call(method='GET', url=url, params=query_params)
        if response:
            return response
    except Exception as err:
        logger.exception(str(err))
        raise ConnectorError(str(err))


def get_all_support_group_values(config, params):
    try:
        ivanti = Ivanti(config)
        url = "StandardUserTeams"

        query_params = {
            "$select": "Team,RecId"
        }
        response = ivanti.make_rest_call(method='GET', url=url, params=query_params)
        if response:
            return response
    except Exception as err:
        logger.exception(str(err))
        raise ConnectorError(str(err))


def get_service_impacted(config, params):
    try:
        ivanti = Ivanti(config)
        url = "ServiceImpacteds"

        service_impacted = params.get("service_impacted")

        query_params = {
            "$filter": f"ServiceImpacted eq '{service_impacted}'",
            "$select": "ServiceImpacted,RecId"
        }
        response = ivanti.make_rest_call(method='GET', url=url, params=query_params)
        if response:
            return response
    except Exception as err:
        logger.exception(str(err))
        raise ConnectorError(str(err))


def get_all_service_impacted_values(config, params):
    try:
        ivanti = Ivanti(config)
        url = "ServiceImpacteds"

        query_params = {
            "$select": "ServiceImpacted,RecId"
        }
        response = ivanti.make_rest_call(method='GET', url=url, params=query_params)
        if response:
            return response
    except Exception as err:
        logger.exception(str(err))
        raise ConnectorError(str(err))


def get_source(config, params):
    try:
        ivanti = Ivanti(config)
        url = "IncidentSources"

        source = params.get("source")

        query_params = {
            "$filter": f"Source eq '{source}'",
            "$select": "Source,RecId"
        }
        response = ivanti.make_rest_call(method='GET', url=url, params=query_params)
        if response:
            return response
    except Exception as err:
        logger.exception(str(err))
        raise ConnectorError(str(err))


def get_all_source_values(config, params):
    try:
        ivanti = Ivanti(config)
        url = "IncidentSources"
        query_params = {
            "$select": "Source,RecId"
        }
        response = ivanti.make_rest_call(method='GET', url=url, params=query_params)
        if response:
            return response
    except Exception as err:
        logger.exception(str(err))
        raise ConnectorError(str(err))


def create_incident(config, params):
    try:
        ivanti = Ivanti(config)
        url = "incidents"

        payload = {
            # Required Fields
            "Subject": params.get("subject"), 
            "Symptom": params.get("symptom"),

            "ProfileLink_RecID": params.get("profileLinkRecID"),
            "ProfileLink_Category": params.get("profileLinkCategory"),

            "Service": params.get("service"),
            "Service_Valid": params.get("serviceValid"),

            "Category": params.get("category"),
            "Category_Valid": params.get("categoryValid"),

            "OwnerTeam": params.get("ownerTeam"),
            "OwnerTeam_Valid": params.get("ownerTeamValid"),

            "Source": params.get("source"),
            "Source_Valid": params.get("sourceValid"),

            # Optional Fields
            "AlternateContactLink_RecID": params.get("alternateContactLinkRecID"),
            "AlternateContactLink_Category": params.get("alternateContactLinkCategory"),

            "Urgency": params.get("urgency"),
            "Urgency_Valid": params.get("urgencyValid"),

            "Impact": params.get("impact"),
            "Impact_Valid": params.get("impactValid"),

            "U_SubCategory": params.get("subCategory"),
            "U_SubCategory_Valid": params.get("subCategoryValid"),

            "U_IncidentType": params.get("incidentType"),
            "U_IncidentType_Valid": params.get("incidentTypeValid"),

            "ServiceImpacted": params.get("serviceImpacted"),
            "ServiceImpacted_Valid": params.get("serviceImpactedValid")

        }

        filtered_payload = build_payload(payload)

        response = ivanti.make_rest_call(
            method='POST', url=url, data=json.dumps(filtered_payload))

        if response:
            return response
    except Exception as err:
        logger.exception(str(err))
        raise ConnectorError(str(err))


def _check_health(config):
    try:
        ivanti = Ivanti(config)
        url = "Employees"
        params = {"$select": "DisplayName,RecId"}

        response = ivanti.make_rest_call(method='GET', url=url, params=params)
        if response:
            return True
        else:
            raise ConnectorError("Invalid URL or API token")
    except Exception:
        logger.error("Invalid URL or API token")
        raise ConnectorError("Invalid URL or API token")


operations = {
    'get_caller_requested_for_employee': get_caller_requested_for_employee,
    'get_all_employees': get_all_employees,
    'get_urgency': get_urgency,
    'get_all_urgency_values': get_all_urgency_values,
    'get_impact': get_impact,
    'get_all_impact_values': get_all_impact_values,
    'get_service': get_service,
    'get_all_service_values': get_all_service_values,
    'get_category': get_category,
    'get_all_category_values': get_all_category_values,
    'get_subcategory': get_subcategory,
    'get_all_subcategory_values': get_all_subcategory_values,
    'get_incident_type': get_incident_type,
    'get_all_incident_type_values': get_all_incident_type_values,
    'get_support_group': get_support_group,
    'get_all_support_group_values': get_all_support_group_values,
    'get_service_impacted': get_service_impacted,
    'get_all_service_impacted_values': get_all_service_impacted_values, 
    'get_source': get_source,
    'get_all_source_values': get_all_source_values,
    'create_incident': create_incident
}
