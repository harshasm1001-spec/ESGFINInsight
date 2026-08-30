import jsPDF from 'jspdf';
import 'jspdf-autotable';
import * as XLSX from 'xlsx';

/**
 * Export data to a formatted PDF with a title and a table.
 * @param {Array} data - Array of objects containing the data
 * @param {Array} columns - Array of column definitions for the table [{header: 'Name', dataKey: 'name'}]
 * @param {String} title - Title of the PDF document
 * @param {String} filename - Name of the downloaded file
 */
export const exportToPDF = (data, columns, title, filename) => {
  const doc = new jsPDF();
  
  // Add Title
  doc.setFontSize(18);
  doc.setTextColor(15, 23, 42); // slate-900
  doc.text(title, 14, 22);
  
  // Add Timestamp
  doc.setFontSize(10);
  doc.setTextColor(100, 116, 139); // slate-500
  doc.text(`Generated on: ${new Date().toLocaleString()}`, 14, 30);
  
  // Add AutoTable
  doc.autoTable({
    startY: 36,
    head: [columns.map(col => col.header)],
    body: data.map(row => columns.map(col => {
      const val = row[col.dataKey];
      return typeof val === 'number' ? val.toFixed(2) : val;
    })),
    theme: 'grid',
    headStyles: { fillColor: [79, 70, 229] }, // indigo-600
    styles: { fontSize: 10, cellPadding: 3 },
    alternateRowStyles: { fillColor: [248, 250, 252] }, // slate-50
  });

  doc.save(`${filename}.pdf`);
};

export const exportToExcel = (data, filename, sheetName = 'Data') => {
  const worksheet = XLSX.utils.json_to_sheet(data);
  const workbook = XLSX.utils.book_new();
  XLSX.utils.book_append_sheet(workbook, worksheet, sheetName);
  
  // Ensure the filename ends with .xlsx
  const finalFilename = filename.endsWith('.xlsx') ? filename : `${filename}.xlsx`;
  XLSX.writeFile(workbook, finalFilename);
};

/**
 * Export data to a multi-sheet Excel file.
 * @param {Object} sheets - An object where keys are sheet names and values are arrays of objects (the data).
 * @param {String} filename - Name of the downloaded file.
 */
export const exportMultiSheetExcel = (sheets, filename) => {
  const workbook = XLSX.utils.book_new();
  
  for (const [sheetName, data] of Object.entries(sheets)) {
    // If the data is empty or invalid, skip or write an empty sheet
    if (!data || !Array.isArray(data)) continue;
    const worksheet = XLSX.utils.json_to_sheet(data);
    XLSX.utils.book_append_sheet(workbook, worksheet, sheetName.substring(0, 31)); // Excel limits sheet names to 31 chars
  }
  
  const finalFilename = filename.endsWith('.xlsx') ? filename : `${filename}.xlsx`;
  XLSX.writeFile(workbook, finalFilename);
};

/**
 * Export complex structured enterprise report to PDF.
 * @param {Object} reportData - The JSON report snapshot from the backend.
 * @param {String} filename - Name of the downloaded file.
 */
export const exportEnterpriseReportPDF = (reportData, filename) => {
  const doc = new jsPDF();
  
  // Cover Page
  doc.setFontSize(24);
  doc.setTextColor(15, 23, 42); // slate-900
  doc.text("ESGFIN INSIGHT", 105, 60, { align: "center" });
  
  doc.setFontSize(16);
  doc.setTextColor(16, 185, 129); // emerald-500
  doc.text(reportData.report_type + " REPORT", 105, 75, { align: "center" });
  
  doc.setFontSize(12);
  doc.setTextColor(100, 116, 139); // slate-500
  doc.text(`Version: ${reportData.version}`, 105, 90, { align: "center" });
  doc.text(`Generated on: ${new Date(reportData.created_at).toLocaleString()}`, 105, 100, { align: "center" });
  doc.text(`Status: ${reportData.status}`, 105, 110, { align: "center" });
  
  // Add a new page for actual content
  doc.addPage();
  
  // Content Page Header
  doc.setFontSize(16);
  doc.setTextColor(15, 23, 42);
  doc.text("Report Details", 14, 22);
  
  // Simply dump JSON string for now if it's too complex to map without knowing exact structure
  // In a real implementation, you'd have specific drawing logic per report_type (e.g., Executive vs ESG)
  doc.setFontSize(10);
  const jsonString = JSON.stringify(reportData.data, null, 2);
  const lines = doc.splitTextToSize(jsonString, 180);
  
  // Basic pagination for long text
  let y = 35;
  for (let i = 0; i < lines.length; i++) {
    if (y > 280) {
      doc.addPage();
      y = 20;
    }
    doc.text(lines[i], 14, y);
    y += 5;
  }
  
  doc.save(`${filename}.pdf`);
};
