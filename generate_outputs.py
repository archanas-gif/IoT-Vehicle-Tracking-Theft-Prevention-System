from python_simulation.report_generator import ReportGenerator
from python_simulation.charts import ChartGenerator

report = ReportGenerator()
chart = ChartGenerator()

report.generate_pdf()
chart.generate_charts()

print("All Outputs Generated")