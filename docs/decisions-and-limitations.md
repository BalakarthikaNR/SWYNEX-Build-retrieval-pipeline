# Decisions, Assumptions, and Limitations

## 1. Project Scope
This project implements a local retrieval pipeline for a simulated document assistant. Its purpose is to retrieve relevant records from the supplied practice dataset based on a user's question.

The project focuses on retrieval. It does not generate new answers using an LLM.

## 2. Input Data and Assumptions
- Used the supplied `practice-data.csv` as the retrieval dataset.
- Used the supplied data dictionary to understand the dataset fields.
- The dataset contains 24 practice records.
- Treated the supplied content as fictional practice data.
- Preserved document IDs as text identifiers.
- Did not introduce external or unlicensed content.

## 3. Technical Decisions
- Used Python and its standard library to avoid external dependencies.
- Used CSV processing to load the supplied records.
- Used text tokenization and stopword filtering to prepare searchable content.
- Built an in-memory lexical index.
- Used term-frequency and inverse-document-frequency-based scoring for ranking relevant records.
- Returned the top three matching records by default.
- Included the document ID, section, excerpt, expected answer, and retrieval score in the output.
- Added input validation for empty queries and invalid top-k values.
- Kept retrieval local and offline; no paid APIs or external services are required.

## 4. Validation
The validation script checks three cases:
- T01: Normal input — verifies that a relevant record can be retrieved.
- T02: Missing or empty input — verifies that the system handles empty input safely.
- T03: Constraint violation — verifies that an invalid top-k value is rejected.

All three validation cases passed during testing. Results are recorded in the `evidence` folder.

## 5. Limitations
- Retrieval is lexical and depends on overlapping words; it does not understand meaning like a semantic embedding model.
- Synonyms and differently phrased questions may not retrieve the intended record.
- The supplied dataset contains repeated practice patterns, so multiple similar records can appear in the results.
- The index is held in memory and is rebuilt when the program runs.
- The system retrieves supplied expected answers; it does not independently verify or generate answers.
- The small synthetic dataset is suitable for demonstration, not production evaluation.
- No authentication, persistent database, or production security layer is implemented.

## 6. Possible Future Improvements
- Add semantic retrieval using locally available embedding models.
- Add persistent vector storage for larger datasets.
- Expand evaluation with more varied queries and relevance measurements.
- Add a response-generation layer with clear grounding and abstention rules.
- Improve duplicate handling and document-level ranking.

## 7. Responsible Use
The pipeline uses only the supplied practice data. The privacy example demonstrates retrieval of the supplied abstention guidance rather than disclosure of another user's private record.
