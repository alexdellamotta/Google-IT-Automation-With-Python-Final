from reportlab import platypus
from reportlab.platypus import SimpleDocTemplate
from reportlab.platypus import Paragraph, Spacer, Table
from reportlab.lib.styles import getSampleStyleSheet
import os
import datetime


def generate_report(attachment, title, paragraph):
    styles = getSampleStyleSheet()
    report = SimpleDocTemplate(attachment)
    report_title = Paragraph(title, styles["h1"])
    report_table = Table(data=paragraph, style=[(colors.black)], hAlign="LEFT")
    report.build([report_title, report_table])
