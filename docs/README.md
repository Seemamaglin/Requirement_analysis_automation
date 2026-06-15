# Requirement Analysis Automation

## Overview
This project automates requirement analysis using AI and email delivery.
A client requirement text is analyzed using Claude AI and the structured
output is sent to a Gmail account automatically.

## Workflow
1. Read client requirement from text file
2. Use a predefined prompt to analyze requirements with Claude
3. Generate structured output:
   - Functional Requirements
   - Non-Functional Requirements
   - Risks
   - Assumptions
   - Questions
4. Send the analysis via Gmail using Python

## Technologies Used
- Python
- Claude AI
- Gmail SMTP

## Error Handling
- File existence checks
- Secure email authentication using app passwords

## Limitations
- Claude interaction is manual
- Requires internet connectivity

## Future Enhancements
- Integrate Claude API
- Automate document generation
- Add logging and retry mechanisms