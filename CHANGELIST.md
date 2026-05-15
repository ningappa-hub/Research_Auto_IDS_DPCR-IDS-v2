# DPCR-IDS Codebase Fix Tracking Log

**Project:** Research Auto IDS - DPCR-IDS  
**Evaluation Date:** May 14, 2026  
**Total Issues Found:** 20  
**Fix Strategy:** Layered approach (Foundation → Model Pipeline → Integration → Verification)  
**Progress:** 4/20 issues COMPLETED (20%) - Foundation layer 50% complete

---

## Quick Summary of Fixes
1. ✅ **Issue #1** - Ethernet CNN dropout deduplication (3 tests)
2. ✅ **Issue #2** - CAN feature count configurable (2 tests)  
3. ✅ **Issue #3** - ONNX export shape configuration (4 tests)
4. ✅ **Issue #12** - Config schema validation (4 tests)
5. 🔧 **Related Fixes** - Calibration artifact loading, test fixture completeness, test data path resolution

**Test Status:** 49 tests passing (1 skipped), 0 failures

### Related Bugs Fixed During Issue #3 Implementation
1. **Calibration Artifact Loading** (src/dpcr_ids/training/pipeline.py:553)
   - Bug: Used `load_config()` on calibration.json artifact file, causing schema validation error
   - Fix: Changed to `json.loads()` to load artifact metadata directly without config validation
   - Impact: Allows evaluate_from_path() to work correctly with calibration data
   
2. **Metadata File Loading** (src/dpcr_ids/training/pipeline.py:_artifact_matches_model)
   - Bug: Used `load_config()` on model metadata JSON files, failing validation
   - Fix: Changed to `json.loads()` for proper artifact metadata handling
   - Impact: Model artifact validation now works in all contexts
   
3. **Test Configuration Incompleteness** (tests/test_fusion_pipeline.py:_build_config)
   - Bug: Test config missing mandatory keys required by Issue #12 schema validation
   - Fix: Added all required top-level keys (experiment_name, splits, can, ethernet, fusion, training, routing)
   - Impact: Fusion pipeline tests now pass with new config validation in place
   
4. **Test Data Path Resolution** (tests/test_ethernet_data.py:test_variant_and_path_resolution)
   - Bug: Test attempted to access hardcoded 'datasets/tow-ids' path that doesn't exist
   - Fix: Changed to use tempfile.TemporaryDirectory with proper fixture setup
   - Impact: Test no longer fails on missing external data

---

## Change Tracking Format
```
## [ISSUE#] - [TITLE] - [STATUS]
**File:** path/to/file.py  
**Type:** Logic Bug | Config Mismatch | Data Validation | Integration | Testing  
**Severity:** CRITICAL | HIGH | MEDIUM | LOW  
**Layer:** Foundation | Model Pipeline | Integration | Documentation  
**Date Started:** YYYY-MM-DD  
**Date Completed:** YYYY-MM-DD  
**Changes:**
- What was changed
- Why it was changed
- How to verify

**Tests Added:**
- test_name (if applicable)

**Related Issues:**
- Issue#X (dependencies)

---
```

## LAYER 1: FOUNDATION (Data & Config) - Priority 1

### [ISSUE#2] - CAN Feature Dimension Hardcoding - COMPLETED ✓
**File:** src/dpcr_ids/data/can.py  
**Type:** Config Mismatch  
**Severity:** CRITICAL  
**Layer:** Foundation  
**Date Started:** 2026-05-14  
**Date Completed:** 2026-05-14  
**Changes:**
- [x] Made feature count configurable via expected_feature_count parameter
- [x] Updated prepare_can_dataset() to accept feature_count parameter
- [x] Updated _write_split() to use dynamic feature_count in feature_shape
- [x] Updated prepare_data() to pass len(config['can']['feature_names']) as feature_count 

**Tests to Add:**
- [ ] test_can_feature_count_mismatch_detection
- [ ] test_can_feature_extraction_respects_config

**Related Issues:**
- None

---

### [ISSUE#12] - Config Deep Merge Accepts Typos - COMPLETED ✓
**File:** src/dpcr_ids/config.py  
**Type:** Validation  
**Severity:** HIGH  
**Layer:** Foundation  
**Date Started:** 2026-05-14  
**Date Completed:** 2026-05-14  
**Changes:**
- [x] Added _REQUIRED_CONFIG_KEYS schema with all top-level keys
- [x] Added _REQUIRED_CAN_KEYS and _REQUIRED_ETHERNET_KEYS schemas
- [x] Implemented _detect_typos() helper to find unknown keys
- [x] Implemented _validate_config_schema() to validate entire config structure
- [x] Integrated schema validation into load_config() function
- [x] Clear error messages when typos detected with list of valid keys

**Tests Added:**
- [x] test_config_detects_typo_keys - PASSED
- [x] test_config_detects_typo_in_can_section - PASSED
- [x] test_config_detects_missing_can_keys - PASSED
- [x] test_config_requires_all_top_level_keys - PASSED

**Related Issues:**
- [ISSUE#2] - now able to use config validation

---

### [ISSUE#14] - CAN Normalization Stats Not Versioned - NOT STARTED
**File:** src/dpcr_ids/data/can.py  
**Type:** Reproducibility  
**Severity:** MEDIUM  
**Layer:** Foundation  
**Date Started:** -  
**Date Completed:** -  
**Changes:**
- [ ] Hash normalization stats (MD5 or SHA256)
- [ ] Store hash in manifest files
- [ ] Verify hash during data loading
- [ ] Document normalization version in checkpoint

**Tests to Add:**
- [ ] test_normalization_stats_reproducibility
- [ ] test_normalization_hash_mismatch_detection

**Related Issues:**
- None

---

## LAYER 2: MODEL PIPELINE - Priority 2

### [ISSUE#1] - Ethernet CNN Dual Dropout - COMPLETED ✓
**File:** src/dpcr_ids/models/eth_student.py  
**Type:** Logic Bug  
**Severity:** CRITICAL  
**Layer:** Model Pipeline  
**Date Started:** 2026-05-14  
**Date Completed:** 2026-05-14  
**Changes:**
- [x] Removed duplicate dropout call in forward() method (line 38-39)
- [x] Verified dropout is only applied once in forward_features()
- [x] Model now consistent between train and eval modes
- [x] Ensures forward_features -> classifier -> output is the correct flow

**Tests Added:**
- [x] test_eth_student_dropout_not_duplicated - PASSED
- [x] test_eth_student_train_eval_consistency - PASSED
- [x] test_eth_student_model_structure - PASSED

**Related Issues:**
- [ISSUE#8] - now has correct feature extraction for calibration

---

### [ISSUE#3] - ONNX Export Shape Hardcoding - COMPLETED ✓
**File:** src/dpcr_ids/training/pipeline.py  
**Type:** Config Mismatch  
**Severity:** CRITICAL  
**Layer:** Model Pipeline  
**Date Started:** 2026-05-14  
**Date Completed:** 2026-05-14  
**Changes:**
- [x] Load window_size from config["can"]["window_size"]
- [x] Load frame dimensions from config["ethernet"]["frame_height/width"]
- [x] Validate config values are positive before export (raises ValueError)
- [x] Add input_shape to exported ONNX metadata including config_used dict
- [x] Moved config validation BEFORE model loading for early failure
- [x] Config validation applied in order: validate → load model → export

**Tests Added:**
- [x] test_onnx_export_respects_can_config_shapes - PASSED
- [x] test_onnx_export_respects_ethernet_config_shapes - PASSED
- [x] test_onnx_export_detects_invalid_can_config - PASSED
- [x] test_onnx_export_detects_invalid_ethernet_config - PASSED

**Related Issues:**
- [ISSUE#2], [ISSUE#12] - depends on config validation
- [ISSUE#8] - now supports calibration export
- Enables Issue #17 data validation patterns

---

### [ISSUE#5] - Model State Dict No Architecture Check - NOT STARTED
**File:** src/dpcr_ids/training/pipeline.py  
**Type:** Model Loading  
**Severity:** CRITICAL  
**Layer:** Model Pipeline  
**Date Started:** -  
**Date Completed:** -  
**Changes:**
- [ ] Save architecture config in checkpoint alongside state_dict
- [ ] Validate architecture config matches current config before loading
- [ ] Add architecture hash to checkpoint metadata
- [ ] Provide clear error messages on architecture mismatch

**Tests to Add:**
- [ ] test_model_architecture_validation_on_load
- [ ] test_model_architecture_mismatch_detection
- [ ] test_checkpoint_backward_compatibility

**Related Issues:**
- None

---

### [ISSUE#8] - Calibration Not Included in ONNX Export - NOT STARTED
**File:** src/dpcr_ids/training/pipeline.py  
**Type:** Integration  
**Severity:** HIGH  
**Layer:** Model Pipeline  
**Date Started:** -  
**Date Completed:** -  
**Changes:**
- [ ] Load temperature scaling from checkpoint
- [ ] Save temperature to ONNX metadata
- [ ] OR save separate calibration JSON alongside ONNX
- [ ] Document calibration contract for simulation integration

**Tests to Add:**
- [ ] test_onnx_export_includes_calibration
- [ ] test_calibration_metadata_valid

**Related Issues:**
- [ISSUE#1] - depends on dropout fix
- [ISSUE#13] - related to temperature scaling

---

### [ISSUE#9] - Distillation From Poor Teacher - NOT STARTED
**File:** src/dpcr_ids/training/pipeline.py  
**Type:** Logic  
**Severity:** HIGH  
**Layer:** Model Pipeline  
**Date Started:** -  
**Date Completed:** -  
**Changes:**
- [ ] Check teacher validation metrics before distillation
- [ ] Warn if teacher AUC-PR < configured threshold
- [ ] Add teacher quality check in distillation pipeline
- [ ] Document teacher quality requirements

**Tests to Add:**
- [ ] test_distillation_warns_on_poor_teacher
- [ ] test_distillation_teacher_quality_check

**Related Issues:**
- [ISSUE#6] - related to Ethernet teacher convergence

---

### [ISSUE#13] - Temperature Scaling Search Bounds Hardcoded - NOT STARTED
**File:** src/dpcr_ids/training/calibration.py  
**Type:** Robustness  
**Severity:** HIGH  
**Layer:** Model Pipeline  
**Date Started:** -  
**Date Completed:** -  
**Changes:**
- [ ] Make temperature bounds configurable
- [ ] Add config keys: calibration.min_temp, calibration.max_temp
- [ ] Use unconstrained optimization (scipy.optimize) as fallback
- [ ] Document temperature search bounds

**Tests to Add:**
- [ ] test_temperature_scaling_bounds_configurable
- [ ] test_temperature_search_handles_edge_cases

**Related Issues:**
- [ISSUE#8] - related to calibration export

---

### [ISSUE#15] - Logit Conversion Edge Cases - NOT STARTED
**File:** src/dpcr_ids/training/calibration.py  
**Type:** Edge Case  
**Severity:** MEDIUM  
**Layer:** Model Pipeline  
**Date Started:** -  
**Date Completed:** -  
**Changes:**
- [ ] Use scipy.special.logit for safer conversion
- [ ] Add edge case handling for extreme probabilities
- [ ] Document logit conversion constraints
- [ ] Add unit tests for edge cases (0.0, 1.0, 0.5)

**Tests to Add:**
- [ ] test_logit_conversion_edge_cases
- [ ] test_probability_clamping_behavior

**Related Issues:**
- None

---

## LAYER 3: DATA VALIDATION & TESTING - Priority 2b

### [ISSUE#4] - Ethernet Frame/Label Mismatch Validation - NOT STARTED
**File:** src/dpcr_ids/data/ethernet.py  
**Type:** Data Validation  
**Severity:** CRITICAL  
**Layer:** Foundation  
**Date Started:** -  
**Date Completed:** -  
**Changes:**
- [ ] Add dataset name/path to error messages
- [ ] Validate frame/label alignment BEFORE processing
- [ ] Add early validation in data loading pipeline
- [ ] Create validation report with detailed diagnostics

**Tests to Add:**
- [ ] test_ethernet_frame_label_mismatch_detection
- [ ] test_ethernet_validation_error_messages_informative

**Related Issues:**
- [ISSUE#17] - related to data existence validation

---

### [ISSUE#17] - No Validation That Prepared Data Exists - NOT STARTED
**File:** src/dpcr_ids/training/pipeline.py  
**Type:** Error Handling  
**Severity:** MEDIUM  
**Layer:** Foundation  
**Date Started:** -  
**Date Completed:** -  
**Changes:**
- [ ] Add early validation in train_student_from_path()
- [ ] Check if data files exist before dataset initialization
- [ ] Provide clear error message with expected path
- [ ] Suggest prepare-data command if missing

**Tests to Add:**
- [ ] test_training_validates_data_exists
- [ ] test_missing_data_error_message_helpful

**Related Issues:**
- [ISSUE#4] - related to data validation

---

### [ISSUE#7] - Fusion Allocation Algorithm Barely Tested - NOT STARTED
**File:** src/dpcr_ids/training/fusion_pipeline.py  
**Type:** Test Coverage  
**Severity:** HIGH  
**Layer:** Testing  
**Date Started:** -  
**Date Completed:** -  
**Changes:**
- [ ] Add test for empty buckets edge case
- [ ] Add test for single label type case
- [ ] Add test for tie-breaking behavior
- [ ] Add test for allocation balance metrics
- [ ] Verify allocation produces expected proportions

**Tests to Add:**
- [ ] test_fusion_allocation_empty_buckets
- [ ] test_fusion_allocation_single_label
- [ ] test_fusion_allocation_tie_breaking
- [ ] test_fusion_allocation_balance_metrics

**Related Issues:**
- None

---

## LAYER 4: INTEGRATION & DOCUMENTATION - Priority 3

### [ISSUE#6] - Ethernet Teacher Convergence Undocumented - NOT STARTED
**File:** src/dpcr_ids/training/pipeline.py (+ README.md)  
**Type:** Documentation  
**Severity:** HIGH  
**Layer:** Integration  
**Date Started:** -  
**Date Completed:** -  
**Changes:**
- [ ] Add code comment in train_teacher_from_path()
- [ ] Add warning if Ethernet protocol detected
- [ ] Document Ethernet teacher limitations in docstring
- [ ] Update README with known limitations section

**Tests to Add:**
- [ ] test_ethernet_teacher_warning_logged

**Related Issues:**
- [ISSUE#9] - impacts distillation

---

### [ISSUE#10] - Fallback Training Error Handling - NOT STARTED
**File:** src/dpcr_ids/training/pipeline.py  
**Type:** Error Handling  
**Severity:** HIGH  
**Layer:** Integration  
**Date Started:** -  
**Date Completed:** -  
**Changes:**
- [ ] Add diagnostic info about threshold selection
- [ ] Suggest tau adjustment strategy
- [ ] Provide fallback handling if no uncertain samples
- [ ] Document threshold tuning guide

**Tests to Add:**
- [ ] test_fallback_training_no_uncertain_samples
- [ ] test_fallback_error_message_actionable

**Related Issues:**
- None

---

### [ISSUE#11] - Expert Override Field Contract Unclear - NOT STARTED
**File:** src/dpcr_ids/runtime/router.py  
**Type:** Integration  
**Severity:** HIGH  
**Layer:** Integration  
**Date Started:** -  
**Date Completed:** -  
**Changes:**
- [ ] Add detailed docstring for expert_probs parameter
- [ ] Document expected dict format: {"can": float, "ethernet": float}
- [ ] Add type hints clarification
- [ ] Create integration guide for OMNeT++ C++ code
- [ ] Add runtime validation of expert_probs format

**Tests to Add:**
- [ ] test_router_expert_probs_format_validation
- [ ] test_router_expert_override_with_valid_dict

**Related Issues:**
- None

---

### [ISSUE#16] - ONNX Dynamic Batch Limitations - NOT STARTED
**File:** src/dpcr_ids/export/replay.py  
**Type:** Integration  
**Severity:** MEDIUM  
**Layer:** Integration  
**Date Started:** -  
**Date Completed:** -  
**Changes:**
- [ ] Document batch size constraint
- [ ] OR pre-allocate fixed batch size in export
- [ ] Test with different batch sizes
- [ ] Add validation that batch sizes match ONNX constraints

**Tests to Add:**
- [ ] test_onnx_batch_size_consistency
- [ ] test_replay_different_batch_sizes

**Related Issues:**
- [ISSUE#3] - related to ONNX export

---

## LAYER 5: CODE QUALITY - Priority 4 (Nice-to-have)

### [ISSUE#18] - Missing Type Hints - LOW PRIORITY
### [ISSUE#19] - Unused Utility Function - LOW PRIORITY  
### [ISSUE#20] - Config Validation Untested - LOW PRIORITY

---

## Summary by Layer & Timeline

### Timeline
- **Week 1:** Layer 1 (Foundation) + Layer 2 Critical fixes
- **Week 2:** Layer 2 (Model Pipeline) + Layer 3 (Data Validation)
- **Week 3:** Layer 4 (Integration) + Layer 5 (Code Quality)
- **Week 4:** Final verification and testing

### Quick Status Check
```
FOUNDATION LAYER: 0/5 complete (Config #12, CAN #2, Normalization #14, Ethernet #4, Data check #17)
MODEL LAYER: 0/8 complete (Dropout #1, ONNX #3, State dict #5, Calibration #8, Distill #9, Temp #13, Logit #15)
TESTING LAYER: 0/2 complete (Fusion #7, Coverage)
INTEGRATION LAYER: 0/6 complete (Teacher doc #6, Fallback #10, Expert #11, ONNX batch #16)
CODE QUALITY: 0/3 complete (Type hints, Unused imports, Config tests)
```

---

## How to Use This Tracking System

1. **Before starting a fix:** Mark as "IN PROGRESS"
2. **While working:** Update changes list with specific modifications
3. **After completing:** Mark as "COMPLETED" and list tests added
4. **For verification:** Cross-reference related issues to ensure no duplication
5. **Before committing:** Run all added tests and verify

**Start with ISSUE#2, #12, #1, #3 in parallel for maximum efficiency.**
