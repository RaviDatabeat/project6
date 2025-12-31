from gamservices import GAMReportClient
import json
from googleads import ad_manager



application_name = "MyGAMReportScript"
network_code = "40576787"
service_account_json = "mediamint-service-account.json"

with open(service_account_json, "r") as f:
    service_account_dict = json.load(f)

client = GAMReportClient.from_service_account_obj(
    application_name=application_name,
    network_code=network_code,
    service_account_dict=service_account_dict,
)
statement = ad_manager.StatementBuilder(version=client.version).Limit(10)
response = client.report_service.getSavedQueriesByStatement(
    statement.ToStatement()
)

print(response)



report_id = 16588104289

try:
    report = client.get_saved_query(report_id)
#     print(
#     report.id,
#     report.name,
#     report.isCompatibleWithApiVersion,
#     report.reportQuery
# )
    print(f"Got report: {report.name}")
    print(f" Compatible: {report.isCompatibleWithApiVersion}")
    print(f" Has query: {report.reportQuery is not None}")
    if not report.isCompatibleWithApiVersion or not report.reportQuery:
        raise RuntimeError(
            f"Saved query {report.id} is not runnable via API"
        )
    
    print(f"reportQuery value: {report.reportQuery}")

    print("\n Trying to run report")
    job = client.run_report(report)
    print(f" Report job created: {job['id']}")
        
except Exception as e:
    print(f" ERROR: {type(e).__name__}")
    print(f"Error message: {str(e)}")
    print("\nFULL ERROR TRACE:")
    import traceback
    traceback.print_exc()