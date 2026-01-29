# UI / UX Wireframes and Mockups (Descriptions)

This document provides textual wireframe descriptions and suggested UI/UX improvements.

## Home / Prediction Page

Layout:
- Top navigation bar with project title and tabs: Single Prediction | Batch Prediction | Statistics | History
- Left/center panel: form fields (Gender, Race/Ethnicity, Parental Education, Lunch, Test Prep)
- Primary CTA: Predict (large colored button)
- Right/below: prediction card showing predicted math score, a short message, and a progress bar

UX Notes:
- Use clear labels and helper text; default placeholder values to prompt valid entries
- Validate inputs client-side before POSTing
- Provide friendly messages and suggestions when predicted score is low

## Batch Prediction

- Large textarea for JSON input or CSV upload
- Button to process batch
- Results table with student name, predicted score, and performance label

## History Page

- Table with columns: ID, Gender, Math, Reading, Writing, Prediction, Timestamp
- Filter controls (date range, performance bucket)
- Export button to download CSV

## Mobile Considerations

- Stack form fields vertically
- Large tap targets for buttons
- Collapse heavy charts into accordions to save vertical space

## Accessibility

- Use semantic HTML and ARIA labels
- Ensure color contrast on prediction cards
- Keyboard navigable forms and buttons

These descriptions provide sufficient detail for a basic visual mockup or prototype using Figma/Sketch.
