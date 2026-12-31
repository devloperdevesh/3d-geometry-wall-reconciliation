# Technical Report
## 3D Geometry Wall Reconciliation
Contineu AI – Internship Take-home Assignment

**Author:** Devesh Chauhan

## 1. Problem Statement

The objective is to compare a building wall model against a 3D point-cloud
scan and propose a minimal set of justified wall edits.

The system must distinguish between observed geometric differences and
insufficient scan coverage. A gap alone is not sufficient evidence to
remove a wall.

## 2. Proposed Method

### 2.1 Preprocessing

The implementation provides point validation and voxel-grid downsampling.
Invalid coordinates are discarded.

### 2.2 Registration

A median translation estimator is provided for corresponding point sets.
This is a utility, not yet a complete global registration algorithm.

### 2.3 Geometry

Basic 2D wall length and point-to-segment distance operations are provided.

### 2.4 Reconciliation

The final decision algorithm is not yet implemented. MOVE, ADD, REMOVE
and UNCERTAIN decisions must be based on evidence and verified thresholds.

## 3. Evaluation

Practice cases must be evaluated using the official scoring implementation.
No performance score is claimed in this report until measured results exist.

## 4. Failure Modes

- Partial scan coverage can make existing walls appear absent.
- Occlusion can produce false gaps.
- Local geometric variation can violate a global translation assumption.
- Sparse point clouds can make wall association unreliable.

## 5. Generalisation

Thresholds must be selected using practice cases and tested without
hard-coding individual case answers.

## 6. AI Tools and Verification

Document the AI tools used and distinguish generated scaffolding from
independently implemented and tested logic.

Record actual test commands, results, and manual verification here.

## 7. Limitations and Next Steps

Complete wall association, scan-based candidate detection, edit generation,
and official score evaluation before submission.
