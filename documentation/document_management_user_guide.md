# Document Management Module - User Guide

---

## Overview
This guide explains how to use the Document Management features of the Judicial Management System (JMS). It is designed for non-technical users such as lawyers, clerks, and court staff.

---

## Key Features
- Upload documents (pleadings, motions, evidence) to a case
- View all documents linked to a case
- Download documents
- Document versioning and audit trail

---

## Typical Workflows

### 1. Uploading a Document
1. Log in to JMS.
2. Navigate to the relevant case.
3. Click "Upload Document" and select the file.
4. Choose the document type (e.g., Pleading, Motion, Evidence).
5. Submit. The system saves the document and tracks the uploader and time.

### 2. Viewing Case Documents
1. Open the case details page.
2. Go to the "Documents" tab.
3. See a list of all documents, including version numbers and upload dates.

### 3. Downloading a Document
1. In the document list, click the "Download" button next to the desired document.
2. The file will be downloaded to your device.

---

## Workflow Diagram
```mermaid
flowchart TD
    A[Start] --> B[Login to JMS]
    B --> C[Select Case]
    C --> D[Upload/View/Download Document]
    D --> E[System Saves/Displays Document]
    E --> F[End]
```

---

## Notes for Users
- Each new upload of the same document type for a case increases the version number.
- All uploads are logged for security and audit purposes.
- Only authorized users (lawyers, clerks) can upload or download documents.
- If you have trouble uploading or downloading, contact your system administrator.
