import pandas as pd
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)
from reportlab.lib.styles import getSampleStyleSheet


class ReportGenerator:

    def generate_pdf(self):

        csv_file = "data/vehicle_logs.csv"

        df = pd.read_csv(csv_file)

        pdf_file = "outputs/tracking_report.pdf"

        doc = SimpleDocTemplate(pdf_file)

        styles = getSampleStyleSheet()

        content = []

        content.append(
            Paragraph(
                "Vehicle Tracking Report",
                styles["Title"]
            )
        )

        content.append(Spacer(1, 12))

        content.append(
            Paragraph(
                f"Total Records: {len(df)}",
                styles["Normal"]
            )
        )

        content.append(Spacer(1, 12))

        for _, row in df.tail(10).iterrows():

            text = (
                f"{row['Timestamp']} | "
                f"Lat:{row['Latitude']} | "
                f"Lon:{row['Longitude']} | "
                f"Theft:{row['TheftStatus']}"
            )

            content.append(
                Paragraph(text, styles["Normal"])
            )

        doc.build(content)

        print("PDF Report Generated")