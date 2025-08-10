#!/usr/bin/env python3
"""
B-MAD Compliance Tracker
Universal quality assurance tracking system for B-MAD methodology.

This module provides comprehensive tracking and validation of B-MAD quality gates
across all phases of development, ensuring systematic excellence in any project domain.

Author: Repo Seed Foundation
Version: 1.0.0
License: MIT
"""

import yaml
import json
import logging
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, List, Any, Optional, Tuple
from dataclasses import dataclass, field
from enum import Enum
import math

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class PhaseType(Enum):
    """B-MAD phases."""
    BUILD = "build_phase"
    MEASURE = "measure_phase"
    ANALYZE = "analyze_phase"
    DEPLOY = "deploy_phase"

class GateStatus(Enum):
    """Quality gate validation status."""
    PENDING = "pending"
    PASSED = "passed"
    FAILED = "failed"
    BLOCKED = "blocked"
    NOT_APPLICABLE = "not_applicable"

@dataclass
class GateResult:
    """Result of quality gate validation."""
    gate_id: str
    gate_name: str
    status: GateStatus
    score: float
    max_score: float
    validation_method: str
    timestamp: str
    criteria_results: Dict[str, bool] = field(default_factory=dict)
    evidence: List[str] = field(default_factory=list)
    notes: str = ""
    validator: str = ""

@dataclass
class PhaseResult:
    """Result of B-MAD phase compliance."""
    phase: PhaseType
    gates: List[GateResult]
    overall_score: float
    max_score: float
    compliance_percentage: float
    status: str  # "passed", "failed", "in_progress"
    timestamp: str
    
    @property
    def passed_gates(self) -> int:
        """Number of gates that passed."""
        return len([g for g in self.gates if g.status == GateStatus.PASSED])
    
    @property
    def failed_gates(self) -> int:
        """Number of gates that failed."""
        return len([g for g in self.gates if g.status == GateStatus.FAILED])
    
    @property
    def total_gates(self) -> int:
        """Total number of gates."""
        return len(self.gates)

class BMADComplianceTracker:
    """
    Comprehensive B-MAD compliance tracking and validation system.
    
    Provides systematic tracking of quality gates across all B-MAD phases
    with automated scoring, compliance measurement, and reporting.
    """
    
    def __init__(self, config_path: str = None, project_name: str = "Default Project"):
        """Initialize compliance tracker with configuration."""
        self.project_name = project_name
        self.config_path = config_path or "frameworks/bmad/quality-gates.yaml"
        self.config = self._load_config()
        
        # Initialize tracking data
        self.phase_results: Dict[PhaseType, PhaseResult] = {}
        self.project_metadata = {
            "project_name": project_name,
            "created_at": datetime.now(timezone.utc).isoformat(),
            "last_updated": datetime.now(timezone.utc).isoformat(),
            "bmad_version": "1.0.0"
        }
        
        # Performance metrics
        self.metrics = {
            "total_validations": 0,
            "automated_validations": 0,
            "manual_validations": 0,
            "average_gate_score": 0.0,
            "compliance_trend": []
        }
        
        logger.info(f"Initialized B-MAD Compliance Tracker for project: {project_name}")
    
    def _load_config(self) -> Dict[str, Any]:
        """Load quality gates configuration from YAML file."""
        try:
            config_file = Path(self.config_path)
            if not config_file.exists():
                logger.warning(f"Config file not found: {self.config_path}, using defaults")
                return self._get_default_config()
            
            with open(config_file, 'r') as f:
                config = yaml.safe_load(f)
                
            logger.info(f"Loaded B-MAD configuration from {self.config_path}")
            return config
            
        except Exception as e:
            logger.error(f"Failed to load configuration: {e}")
            return self._get_default_config()
    
    def _get_default_config(self) -> Dict[str, Any]:
        """Get default configuration if config file is not available."""
        return {
            "version": "1.0",
            "compliance_target": 95,
            "build_phase": {"target_compliance": 95, "gates": {}},
            "measure_phase": {"target_compliance": 92, "gates": {}},
            "analyze_phase": {"target_compliance": 94, "gates": {}},
            "deploy_phase": {"target_compliance": 96, "gates": {}},
            "compliance_configuration": {
                "scoring_method": "weighted_average",
                "minimum_gate_score": 70,
                "phase_passing_score": 90,
                "overall_passing_score": 95
            }
        }
    
    def validate_gate(self, 
                     phase: PhaseType, 
                     gate_id: str, 
                     criteria_results: Dict[str, bool],
                     evidence: List[str] = None,
                     notes: str = "",
                     validator: str = "") -> GateResult:
        """
        Validate a specific quality gate with provided criteria results.
        
        Args:
            phase: B-MAD phase (BUILD, MEASURE, ANALYZE, DEPLOY)
            gate_id: Unique identifier for the quality gate
            criteria_results: Dictionary mapping criteria to pass/fail status
            evidence: Supporting evidence for validation
            notes: Additional notes about validation
            validator: Name/ID of person who performed validation
            
        Returns:
            GateResult object with validation results
        """
        try:
            # Get gate configuration
            phase_config = self.config.get(phase.value, {})
            gates_config = phase_config.get("gates", {})
            gate_config = gates_config.get(gate_id, {})
            
            if not gate_config:
                logger.warning(f"Gate configuration not found for {gate_id}")
                # Create minimal gate configuration
                gate_config = {
                    "name": gate_id,
                    "description": f"Quality gate {gate_id}",
                    "weight": 10,
                    "required": True,
                    "criteria": list(criteria_results.keys())
                }
            
            # Calculate gate score
            total_criteria = len(criteria_results)
            passed_criteria = sum(1 for passed in criteria_results.values() if passed)
            
            if total_criteria == 0:
                score = 0
                max_score = 0
            else:
                weight = gate_config.get("weight", 10)
                score = (passed_criteria / total_criteria) * weight
                max_score = weight
            
            # Determine gate status
            if total_criteria == 0:
                status = GateStatus.NOT_APPLICABLE
            elif passed_criteria == total_criteria:
                status = GateStatus.PASSED
            elif score >= self.config["compliance_configuration"]["minimum_gate_score"] * weight / 100:
                status = GateStatus.PASSED  # Partial pass if above minimum
            else:
                status = GateStatus.FAILED
            
            # Create result
            result = GateResult(
                gate_id=gate_id,
                gate_name=gate_config.get("name", gate_id),
                status=status,
                score=score,
                max_score=max_score,
                validation_method=gate_config.get("validation_method", "manual"),
                timestamp=datetime.now(timezone.utc).isoformat(),
                criteria_results=criteria_results,
                evidence=evidence or [],
                notes=notes,
                validator=validator
            )
            
            # Update metrics
            self.metrics["total_validations"] += 1
            if "automated" in result.validation_method.lower():
                self.metrics["automated_validations"] += 1
            else:
                self.metrics["manual_validations"] += 1
            
            logger.info(f"Validated gate {gate_id}: {status.value} (score: {score:.1f}/{max_score})")
            return result
            
        except Exception as e:
            logger.error(f"Failed to validate gate {gate_id}: {e}")
            # Return failed result
            return GateResult(
                gate_id=gate_id,
                gate_name=gate_id,
                status=GateStatus.FAILED,
                score=0,
                max_score=10,
                validation_method="manual",
                timestamp=datetime.now(timezone.utc).isoformat(),
                criteria_results=criteria_results,
                evidence=[],
                notes=f"Validation failed: {str(e)}",
                validator=validator
            )
    
    def complete_phase(self, phase: PhaseType, gate_results: List[GateResult]) -> PhaseResult:
        """
        Complete a B-MAD phase and calculate overall phase compliance.
        
        Args:
            phase: B-MAD phase being completed
            gate_results: List of all gate validation results for the phase
            
        Returns:
            PhaseResult with overall phase compliance
        """
        try:
            # Calculate phase score
            total_score = sum(gate.score for gate in gate_results)
            max_total_score = sum(gate.max_score for gate in gate_results)
            
            if max_total_score > 0:
                compliance_percentage = (total_score / max_total_score) * 100
            else:
                compliance_percentage = 0
            
            # Determine phase status
            phase_config = self.config.get(phase.value, {})
            target_compliance = phase_config.get("target_compliance", 95)
            
            if compliance_percentage >= target_compliance:
                status = "passed"
            elif compliance_percentage >= self.config["compliance_configuration"]["phase_passing_score"]:
                status = "passed"  # Minimum passing threshold
            else:
                status = "failed"
            
            # Create phase result
            phase_result = PhaseResult(
                phase=phase,
                gates=gate_results,
                overall_score=total_score,
                max_score=max_total_score,
                compliance_percentage=compliance_percentage,
                status=status,
                timestamp=datetime.now(timezone.utc).isoformat()
            )
            
            # Store result
            self.phase_results[phase] = phase_result
            
            # Update project metadata
            self.project_metadata["last_updated"] = datetime.now(timezone.utc).isoformat()
            
            # Update compliance trend
            self.metrics["compliance_trend"].append({
                "phase": phase.value,
                "compliance": compliance_percentage,
                "timestamp": phase_result.timestamp
            })
            
            # Update average gate score
            all_scores = [gate.score / gate.max_score * 100 for gate in gate_results if gate.max_score > 0]
            if all_scores:
                self.metrics["average_gate_score"] = sum(all_scores) / len(all_scores)
            
            logger.info(f"Completed {phase.value}: {status} ({compliance_percentage:.1f}% compliance)")
            return phase_result
            
        except Exception as e:
            logger.error(f"Failed to complete phase {phase.value}: {e}")
            raise
    
    def get_overall_compliance(self) -> Tuple[float, str]:
        """
        Calculate overall project compliance across all completed phases.
        
        Returns:
            Tuple of (compliance_percentage, status)
        """
        if not self.phase_results:
            return 0.0, "not_started"
        
        # Calculate weighted compliance
        total_weight = 0
        weighted_compliance = 0
        
        phase_weights = {
            PhaseType.BUILD: 30,
            PhaseType.MEASURE: 25,
            PhaseType.ANALYZE: 25,
            PhaseType.DEPLOY: 20
        }
        
        for phase, result in self.phase_results.items():
            weight = phase_weights.get(phase, 25)
            total_weight += weight
            weighted_compliance += result.compliance_percentage * weight
        
        if total_weight > 0:
            overall_compliance = weighted_compliance / total_weight
        else:
            overall_compliance = 0
        
        # Determine overall status
        target = self.config.get("compliance_target", 95)
        minimum = self.config["compliance_configuration"]["overall_passing_score"]
        
        if overall_compliance >= target:
            status = "excellent"
        elif overall_compliance >= minimum:
            status = "passed"
        elif overall_compliance >= 80:
            status = "needs_improvement"
        else:
            status = "failed"
        
        return overall_compliance, status
    
    def generate_compliance_report(self) -> Dict[str, Any]:
        """
        Generate comprehensive compliance report.
        
        Returns:
            Dictionary containing complete compliance report
        """
        overall_compliance, overall_status = self.get_overall_compliance()
        
        # Phase summaries
        phase_summaries = {}
        for phase, result in self.phase_results.items():
            phase_summaries[phase.value] = {
                "compliance_percentage": result.compliance_percentage,
                "status": result.status,
                "gates_passed": result.passed_gates,
                "gates_failed": result.failed_gates,
                "total_gates": result.total_gates,
                "score": f"{result.overall_score:.1f}/{result.max_score}",
                "completion_time": result.timestamp
            }
        
        # Gate details
        gate_details = {}
        for phase, result in self.phase_results.items():
            gate_details[phase.value] = []
            for gate in result.gates:
                gate_details[phase.value].append({
                    "gate_id": gate.gate_id,
                    "gate_name": gate.gate_name,
                    "status": gate.status.value,
                    "score_percentage": (gate.score / gate.max_score * 100) if gate.max_score > 0 else 0,
                    "criteria_passed": sum(1 for passed in gate.criteria_results.values() if passed),
                    "criteria_total": len(gate.criteria_results),
                    "validation_method": gate.validation_method,
                    "validator": gate.validator,
                    "notes": gate.notes
                })
        
        # Recommendations
        recommendations = self._generate_recommendations(overall_compliance, overall_status)
        
        report = {
            "report_metadata": {
                "generated_at": datetime.now(timezone.utc).isoformat(),
                "project_name": self.project_name,
                "bmad_version": self.project_metadata["bmad_version"],
                "report_type": "comprehensive_compliance"
            },
            "executive_summary": {
                "overall_compliance": round(overall_compliance, 2),
                "overall_status": overall_status,
                "phases_completed": len(self.phase_results),
                "total_gates_validated": sum(len(result.gates) for result in self.phase_results.values()),
                "gates_passed": sum(result.passed_gates for result in self.phase_results.values()),
                "gates_failed": sum(result.failed_gates for result in self.phase_results.values())
            },
            "phase_results": phase_summaries,
            "gate_details": gate_details,
            "performance_metrics": self.metrics,
            "recommendations": recommendations,
            "compliance_trend": self.metrics["compliance_trend"]
        }
        
        return report
    
    def _generate_recommendations(self, compliance: float, status: str) -> List[Dict[str, Any]]:
        """Generate recommendations based on compliance results."""
        recommendations = []
        
        # Overall recommendations
        if status == "failed":
            recommendations.append({
                "priority": "critical",
                "category": "overall_compliance",
                "title": "Critical Compliance Issues",
                "description": f"Overall compliance ({compliance:.1f}%) is below minimum standards. Immediate action required.",
                "actions": [
                    "Review all failed quality gates",
                    "Implement corrective measures for critical issues",
                    "Re-validate failed gates after fixes",
                    "Consider additional quality assurance measures"
                ]
            })
        
        # Phase-specific recommendations
        for phase, result in self.phase_results.items():
            if result.status == "failed":
                recommendations.append({
                    "priority": "high",
                    "category": f"{phase.value}_compliance",
                    "title": f"{phase.value.replace('_', ' ').title()} Phase Issues",
                    "description": f"{phase.value} compliance ({result.compliance_percentage:.1f}%) below target.",
                    "actions": [
                        f"Review failed gates in {phase.value}",
                        "Address root causes of gate failures",
                        "Strengthen validation processes",
                        "Re-validate after improvements"
                    ]
                })
        
        # Performance recommendations
        if self.metrics["automated_validations"] / max(1, self.metrics["total_validations"]) < 0.5:
            recommendations.append({
                "priority": "medium",
                "category": "automation",
                "title": "Increase Validation Automation",
                "description": "Low percentage of automated validations may slow development.",
                "actions": [
                    "Identify gates suitable for automation",
                    "Implement automated validation tools",
                    "Integrate automation into CI/CD pipeline",
                    "Train team on automated validation tools"
                ]
            })
        
        return recommendations
    
    def export_report(self, file_path: str = None, format: str = "json") -> str:
        """
        Export compliance report to file.
        
        Args:
            file_path: Output file path (auto-generated if None)
            format: Export format ("json" or "yaml")
            
        Returns:
            Path to exported file
        """
        if file_path is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            file_path = f"bmad_compliance_report_{timestamp}.{format}"
        
        report = self.generate_compliance_report()
        
        try:
            with open(file_path, 'w') as f:
                if format.lower() == "yaml":
                    yaml.dump(report, f, default_flow_style=False)
                else:
                    json.dump(report, f, indent=2, default=str)
            
            logger.info(f"Compliance report exported to: {file_path}")
            return file_path
            
        except Exception as e:
            logger.error(f"Failed to export report: {e}")
            raise

def main():
    """Example usage of B-MAD Compliance Tracker."""
    # Initialize tracker
    tracker = BMADComplianceTracker(project_name="Example Project")
    
    # Example: Validate build phase gates
    build_gates = [
        ("build_gate_001", {"requirement_completeness": True, "stakeholder_approval": True}),
        ("build_gate_002", {"architecture_documentation": True, "peer_review": False}),
        ("build_gate_003", {"coding_standards": True, "code_review": True, "static_analysis": True})
    ]
    
    build_results = []
    for gate_id, criteria in build_gates:
        result = tracker.validate_gate(
            PhaseType.BUILD, 
            gate_id, 
            criteria, 
            evidence=[f"Evidence for {gate_id}"],
            notes=f"Validation notes for {gate_id}",
            validator="Test Validator"
        )
        build_results.append(result)
    
    # Complete build phase
    build_phase_result = tracker.complete_phase(PhaseType.BUILD, build_results)
    print(f"Build phase completed: {build_phase_result.status} ({build_phase_result.compliance_percentage:.1f}%)")
    
    # Generate and export report
    report_path = tracker.export_report()
    print(f"Compliance report exported to: {report_path}")
    
    # Print overall compliance
    compliance, status = tracker.get_overall_compliance()
    print(f"Overall compliance: {compliance:.1f}% ({status})")

if __name__ == "__main__":
    main()