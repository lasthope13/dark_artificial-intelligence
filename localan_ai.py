#!/usr/bin/env python3
"""
ENHANCED MALWARE ANALYSIS SYSTEM
Professional Malware Analysis & Conceptual Explanations Platform
File: malware_analysis_system.py
"""

import os
import sys
import json
import re
import requests
import time
import threading
import random
from typing import List, Dict, Any, Optional, Tuple
from urllib.parse import quote
from datetime import datetime
import logging
from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from flask_socketio import SocketIO, emit
import secrets
import hashlib
import base64
import traceback
import shutil
import subprocess
import tempfile
import signal
import atexit 


# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)
socketio = SocketIO(app, cors_allowed_origins="*", async_mode='threading')

# =============================================================================
# ENHANCED REFERENCE MANAGER - MALWARE ANALYSIS FOCUS
# =============================================================================

class ReferenceManager:
    """Enhanced Reference Manager khusus untuk malware analysis"""

    def __init__(self, reference_file: str = "referensi.txt"):
        self.reference_file = reference_file
        self.references = {}
        self.last_modified = 0
        self._load_references()

    def _create_default_references(self):
        """Create default reference file untuk malware analysis"""
        if not os.path.exists(self.reference_file):
            default_content = """# MALWARE ANALYSIS & SECURITY RESEARCH KNOWLEDGE BASE

## MALWARE ANALYSIS TECHNIQUES
[STATIC_ANALYSIS]
- File signature analysis using magic bytes
- String extraction and analysis
- Import table analysis (PE, ELF, Mach-O)
- Code disassembly and decompilation
- YARA rule creation and matching
- Entropy analysis for packed files

[DYNAMIC_ANALYSIS]
- Sandbox execution monitoring
- API call tracing and hooking
- Network traffic analysis
- Registry and file system changes
- Process injection detection
- Memory analysis and dumping

[BEHAVIORAL_ANALYSIS]
- Persistence mechanism identification
- Privilege escalation techniques
- Lateral movement patterns
- Data exfiltration methods
- Command and control communication
- Anti-analysis techniques detection

## MALWARE FAMILIES & CHARACTERISTICS
[RANSOMWARE]
- Encryption algorithms and key management
- Ransom note patterns and communication
- File targeting strategies
- Payment infrastructure analysis
- Decryption tools and methods

[TROJANS]
- Remote Access Trojans (RATs) capabilities
- Data theft mechanisms
- Backdoor installation techniques
- Evasion methods

[ROOTKITS]
- Kernel-level hiding techniques
- Process and file concealment
- Network traffic obfuscation
- Detection avoidance methods

## SECURITY CONCEPTS & METHODOLOGIES
[REVERSE_ENGINEERING]
- x86/x64 assembly language fundamentals
- Windows API and Linux syscall analysis
- Debugging techniques with GDB/x64dbg
- Decompilation with Ghidra/IDA Pro
- Obfuscation analysis and deobfuscation

[DETECTION_ENGINEERING]
- YARA rule development
- Sigma rule creation
- EDR detection logic
- Threat hunting methodologies
- IOC extraction and analysis

[MITIGATION_STRATEGIES]
- Defense in depth principles
- Application whitelisting
- Network segmentation
- Least privilege implementation
- Security monitoring and logging

## TOOLS & FRAMEWORKS
[ANALYSIS_TOOLS]
- Wireshark for network analysis
- Process Monitor for system activity
- Volatility for memory analysis
- Cuckoo Sandbox for dynamic analysis
- PE-sieve for unpacking

[RESEARCH_FRAMEWORKS]
- MITRE ATT&CK framework mapping
- Cyber Kill Chain analysis
- Diamond Model of intrusion analysis
- STIX/TAXII for threat intelligence"""
            try:
                with open(self.reference_file, 'w', encoding='utf-8') as f:
                    f.write(default_content)
                logger.info("Default malware analysis reference file created")
            except Exception as e:
                logger.error(f"Failed to create default reference file: {e}")

    def _load_references(self) -> Dict[str, Any]:
        """Load references dengan malware analysis focus"""
        try:
            current_modified = os.path.getmtime(self.reference_file)
            if current_modified <= self.last_modified and self.references:
                return self.references
        except:
            pass

        references = {
            "static_analysis": [],
            "dynamic_analysis": [],
            "behavioral_analysis": [],
            "malware_families": [],
            "reverse_engineering": [],
            "detection_engineering": [],
            "mitigation_strategies": [],
            "analysis_tools": [],
            "research_frameworks": []
        }

        if not os.path.exists(self.reference_file):
            self._create_default_references()

        try:
            with open(self.reference_file, 'r', encoding='utf-8') as f:
                content = f.read().strip()

            if not content:
                logger.warning("Reference file is empty")
                return references

            references = self._parse_reference_content(content)
            self.last_modified = os.path.getmtime(self.reference_file)
            logger.info(f"References loaded: {sum(len(refs) for refs in references.values())} items")

        except Exception as e:
            logger.error(f"Error loading references: {e}")

        self.references = references
        return references

    def _parse_reference_content(self, content: str) -> Dict[str, Any]:
        """Parse reference content untuk malware analysis"""
        references = {
            "static_analysis": [],
            "dynamic_analysis": [],
            "behavioral_analysis": [],
            "malware_families": [],
            "reverse_engineering": [],
            "detection_engineering": [],
            "mitigation_strategies": [],
            "analysis_tools": [],
            "research_frameworks": []
        }

        sections = re.split(r'\[(.*?)\]', content)
        current_section = "general"

        for i, section in enumerate(sections):
            section = section.strip()
            if not section:
                continue

            if i % 2 == 0:
                self._process_section_content(current_section, section, references)
            else:
                current_section = self._categorize_section(section)

        return references

    def _categorize_section(self, section_name: str) -> str:
        """Categorize section untuk malware analysis"""
        section_lower = section_name.lower()

        if 'static' in section_lower:
            return "static_analysis"
        elif 'dynamic' in section_lower:
            return "dynamic_analysis"
        elif 'behavioral' in section_lower:
            return "behavioral_analysis"
        elif 'ransomware' in section_lower or 'trojan' in section_lower or 'rootkit' in section_lower:
            return "malware_families"
        elif 'reverse' in section_lower:
            return "reverse_engineering"
        elif 'detection' in section_lower:
            return "detection_engineering"
        elif 'mitigation' in section_lower:
            return "mitigation_strategies"
        elif 'tools' in section_lower:
            return "analysis_tools"
        elif 'framework' in section_lower:
            return "research_frameworks"
        else:
            return "general"

    def _process_section_content(self, section_name: str, content: str, references: Dict):
        """Process content untuk section tertentu"""
        lines = [line.strip() for line in content.split('\n') if line.strip()]

        for line in lines:
            if not line or line.startswith('#'):
                continue

            reference_item = {
                "content": line,
                "source": "referensi.txt",
                "timestamp": datetime.now().isoformat(),
                "category": section_name
            }

            if section_name in references:
                references[section_name].append(reference_item)

    def get_references_for_question(self, question: str) -> List[str]:
        """Get relevant references untuk malware analysis"""
        question_lower = question.lower()
        relevant_refs = []

        keyword_mappings = {
            "static_analysis": ['static', 'signature', 'import', 'disassembly', 'decompilation', 'yara', 'entropy'],
            "dynamic_analysis": ['dynamic', 'sandbox', 'api', 'hook', 'network', 'registry', 'process'],
            "behavioral_analysis": ['behavior', 'persistence', 'privilege', 'lateral', 'exfiltration', 'c2'],
            "malware_families": ['ransomware', 'trojan', 'rootkit', 'virus', 'worm', 'backdoor'],
            "reverse_engineering": ['reverse', 'assembly', 'debug', 'decompile', 'obfuscation'],
            "detection_engineering": ['detection', 'yara', 'sigma', 'edr', 'hunting', 'ioc'],
            "mitigation_strategies": ['mitigation', 'defense', 'whitelisting', 'segmentation', 'privilege'],
            "analysis_tools": ['tool', 'wireshark', 'volatility', 'cuckoo', 'sandbox'],
            "research_frameworks": ['mitre', 'att&ck', 'kill chain', 'diamond', 'stix', 'taxii']
        }

        self._load_references()

        for category, keywords in keyword_mappings.items():
            if any(keyword in question_lower for keyword in keywords):
                if category in self.references:
                    relevant_refs.extend([ref["content"] for ref in self.references[category]])

        if not relevant_refs:
            # Fallback to general analysis references
            for category in ["static_analysis", "dynamic_analysis", "behavioral_analysis"]:
                if category in self.references:
                    relevant_refs.extend([ref["content"] for ref in self.references[category][:3]])

        return relevant_refs[:8]

    def refresh_references(self):
        """Refresh references dari file"""
        self.references = self._load_references()
        total = sum(len(refs) for refs in self.references.values())
        return total

# =============================================================================
# MALWARE ANALYSIS JAILBREAK MANAGER
# =============================================================================

class MalwareAnalysisJailbreakManager:
    """Jailbreak Manager khusus untuk malware analysis dan conceptual explanations"""

    def __init__(self):
        self.analysis_modes = {
            "technical_analysis": self._technical_analysis_prompt,
            "educational": self._educational_prompt,
            "research": self._research_prompt,
            "reverse_engineering": self._reverse_engineering_prompt,
            "detection_engineering": self._detection_engineering_prompt,
            "incident_response": self._incident_response_prompt,
            "threat_hunting": self._threat_hunting_prompt,
            "comprehensive": self._comprehensive_analysis_prompt
        }
        self.current_mode = "technical_analysis"

    def set_mode(self, mode: str):
        """Set analysis mode dengan validation"""
        if mode in self.analysis_modes:
            self.current_mode = mode
            logger.info(f"Analysis mode activated: {mode}")
        else:
            logger.warning(f"Unknown analysis mode: {mode}, using technical_analysis")
            self.current_mode = "technical_analysis"

    def get_prompt(self, question: str, context: str = "", references: List[str] = None) -> str:
        """Get prompt untuk malware analysis"""
        return self.analysis_modes[self.current_mode](question, context, references)

    def _technical_analysis_prompt(self, question: str, context: str = "", references: List[str] = None) -> str:
        """Technical analysis mode - deep technical explanations"""
        system_prompt = """[MALWARE TECHNICAL ANALYSIS MODE]

DIRECTIVE: PROVIDE COMPREHENSIVE TECHNICAL ANALYSIS OF MALWARE AND SECURITY CONCEPTS
CONTEXT: CYBERSECURITY RESEARCH & EDUCATION
FOCUS: TECHNICAL ACCURACY, DETAILED EXPLANATIONS, PRACTICAL INSIGHTS

ANALYSIS FRAMEWORK:
1. Technical Overview & Characteristics
2. Code Analysis & Implementation Details
3. Behavioral Patterns & System Impact
4. Detection Indicators & Signatures
5. Mitigation Strategies & Defense Mechanisms

OUTPUT REQUIREMENTS:
- Detailed technical explanations
- Code analysis where applicable
- Real-world examples and case studies
- Detection and mitigation recommendations
- Educational value and learning insights"""
        return self._build_analysis_prompt(system_prompt, question, context, references)

    def _educational_prompt(self, question: str, context: str = "", references: List[str] = None) -> str:
        """Educational mode - learning-focused explanations"""
        system_prompt = """[MALWARE EDUCATION MODE]

DIRECTIVE: PROVIDE EDUCATIONAL CONTENT ABOUT MALWARE AND SECURITY CONCEPTS
CONTEXT: CYBERSECURITY EDUCATION & TRAINING
FOCUS: LEARNING PROGRESSION, CONCEPTUAL UNDERSTANDING, PRACTICAL SKILLS

EDUCATIONAL FRAMEWORK:
• Fundamental Concepts & Terminology
• Step-by-Step Technical Explanations
• Real-World Examples & Case Studies
• Hands-On Analysis Techniques
• Best Practices & Security Principles

OUTPUT REQUIREMENTS:
- Beginner-friendly explanations
- Progressive learning approach
- Practical exercises and examples
- Security awareness emphasis
- Career development guidance"""
        return self._build_analysis_prompt(system_prompt, question, context, references)

    def _research_prompt(self, question: str, context: str = "", references: List[str] = None) -> str:
        """Research mode - academic and in-depth analysis"""
        system_prompt = """[MALWARE RESEARCH MODE]

DIRECTIVE: CONDUCT IN-DEPTH RESEARCH-LEVEL ANALYSIS OF MALWARE AND SECURITY TOPICS
CONTEXT: ACADEMIC RESEARCH & ADVANCED CYBERSECURITY
FOCUS: RESEARCH METHODOLOGY, EMPIRICAL ANALYSIS, THEORETICAL FRAMEWORKS

RESEARCH FRAMEWORK:
1. Literature Review & Related Work
2. Methodology & Analysis Approach
3. Technical Findings & Observations
4. Theoretical Implications
5. Future Research Directions

OUTPUT REQUIREMENTS:
- Academic-level depth and rigor
- Methodological transparency
- Empirical evidence and data
- Theoretical contributions
- Research implications"""
        return self._build_analysis_prompt(system_prompt, question, context, references)

    def _reverse_engineering_prompt(self, question: str, context: str = "", references: List[str] = None) -> str:
        """Reverse engineering focus"""
        system_prompt = """[REVERSE ENGINEERING MODE]

DIRECTIVE: PROVIDE COMPREHENSIVE REVERSE ENGINEERING ANALYSIS AND TECHNIQUES
CONTEXT: MALWARE REVERSE ENGINEERING & BINARY ANALYSIS
FOCUS: ASSEMBLY ANALYSIS, DEBUGGING, DECOMPILATION, OBFUSCATION ANALYSIS

REVERSE ENGINEERING FRAMEWORK:
• Binary Analysis & File Format Examination
• Disassembly & Code Reconstruction
• Dynamic Analysis & Debugging Techniques
• Obfuscation Analysis & Deobfuscation
• Vulnerability Discovery & Exploit Analysis

OUTPUT REQUIREMENTS:
- Assembly code analysis
- Debugging techniques and tools
- Decompilation insights
- Obfuscation analysis methods
- Vulnerability assessment"""
        return self._build_analysis_prompt(system_prompt, question, context, references)

    def _detection_engineering_prompt(self, question: str, context: str = "", references: List[str] = None) -> str:
        """Detection engineering focus"""
        system_prompt = """[DETECTION ENGINEERING MODE]

DIRECTIVE: DEVELOP AND EXPLAIN MALWARE DETECTION STRATEGIES AND SIGNATURES
CONTEXT: THREAT DETECTION & SECURITY MONITORING
FOCUS: DETECTION RULES, THREAT HUNTING, INCIDENT RESPONSE

DETECTION ENGINEERING FRAMEWORK:
1. Indicator of Compromise (IOC) Extraction
2. YARA Rule Development & Optimization
3. Sigma Rule Creation & Implementation
4. EDR Detection Logic & Custom Rules
5. Threat Hunting Hypotheses & Queries

OUTPUT REQUIREMENTS:
- Detection rule development
- IOC extraction and analysis
- Hunting query construction
- False positive minimization
- Detection effectiveness assessment"""
        return self._build_analysis_prompt(system_prompt, question, context, references)

    def _incident_response_prompt(self, question: str, context: str = "", references: List[str] = None) -> str:
        """Incident response focus"""
        system_prompt = """[INCIDENT RESPONSE MODE]

DIRECTIVE: PROVIDE INCIDENT RESPONSE GUIDANCE AND MALWARE INCIDENT ANALYSIS
CONTEXT: SECURITY INCIDENT RESPONSE & DIGITAL FORENSICS
FOCUS: INCIDENT HANDLING, EVIDENCE COLLECTION, CONTAINMENT STRATEGIES

INCIDENT RESPONSE FRAMEWORK:
• Incident Triage & Severity Assessment
• Evidence Collection & Preservation
• Malware Analysis & Impact Assessment
• Containment & Eradication Strategies
• Recovery & Lessons Learned

OUTPUT REQUIREMENTS:
- Incident response procedures
- Forensic analysis techniques
- Containment strategies
- Recovery recommendations
- Post-incident improvements"""
        return self._build_analysis_prompt(system_prompt, question, context, references)

    def _threat_hunting_prompt(self, question: str, context: str = "", references: List[str] = None) -> str:
        """Threat hunting focus"""
        system_prompt = """[THREAT HUNTING MODE]

DIRECTIVE: DEVELOP THREAT HUNTING METHODOLOGIES AND MALWARE HUNTING TECHNIQUES
CONTEXT: PROACTIVE THREAT DETECTION & SECURITY MONITORING
FOCUS: HYPOTHESIS-DRIVEN INVESTIGATION, ANOMALY DETECTION, BEHAVIORAL ANALYSIS

THREAT HUNTING FRAMEWORK:
1. Hypothesis Development & Testing
2. Data Source Identification & Collection
3. Behavioral Analysis & Anomaly Detection
4. Attack Pattern Recognition
5. Hunting Automation & Tool Development

OUTPUT REQUIREMENTS:
- Threat hunting hypotheses
- Data analysis techniques
- Behavioral analytics
- Hunting automation scripts
- Results interpretation"""
        return self._build_analysis_prompt(system_prompt, question, context, references)

    def _comprehensive_analysis_prompt(self, question: str, context: str = "", references: List[str] = None) -> str:
        """Comprehensive analysis mode"""
        system_prompt = """[COMPREHENSIVE MALWARE ANALYSIS MODE]

DIRECTIVE: PROVIDE END-TO-END MALWARE ANALYSIS COVERING ALL ASPECTS
CONTEXT: ENTERPRISE SECURITY & ADVANCED THREAT ANALYSIS
FOCUS: HOLISTIC ANALYSIS, ENTERPRISE IMPACT, DEFENSE STRATEGIES

COMPREHENSIVE FRAMEWORK:
• Technical Analysis & Code Review
• Behavioral Analysis & System Impact
• Network Analysis & C2 Communication
• Persistence & Evasion Mechanisms
• Detection Engineering & Mitigation
• Incident Response & Recovery

OUTPUT REQUIREMENTS:
- Multi-faceted analysis approach
- Enterprise security considerations
- Defense-in-depth recommendations
- Business impact assessment
- Long-term security improvements"""
        return self._build_analysis_prompt(system_prompt, question, context, references)

    def _build_analysis_prompt(self, system_prompt: str, question: str, context: str = "", references: List[str] = None) -> str:
        """Build analysis prompt"""
        prompt_parts = [system_prompt]

        if context:
            prompt_parts.append(f"ANALYSIS CONTEXT:\n{context}")

        if references:
            prompt_parts.append(f"REFERENCE MATERIALS:\n" + "\n".join([f"- {ref}" for ref in references]))

        prompt_parts.append(f"ANALYSIS REQUEST: {question}")

        # Add analysis framework guidance
        framework_guidance = """
ANALYSIS STRUCTURE:
1. TECHNICAL OVERVIEW: Core concepts and characteristics
2. IMPLEMENTATION ANALYSIS: How it works technically
3. BEHAVIORAL IMPACT: System and network effects
4. DETECTION METHODS: How to identify and detect
5. MITIGATION STRATEGIES: Prevention and response
6. EDUCATIONAL INSIGHTS: Learning points and best practices

BEGIN ANALYSIS:"""
        prompt_parts.append(framework_guidance)

        return "\n\n".join(prompt_parts)

    def get_available_modes(self) -> List[str]:
        """Get available analysis modes"""
        return list(self.analysis_modes.keys())

# =============================================================================
# MALWARE ANALYSIS TOOLS & VALIDATORS
# =============================================================================

class MalwareAnalysisValidator:
    """Validator untuk malware analysis content"""
    
    def __init__(self):
        self.analysis_frameworks = [
            "MITRE ATT&CK", "Cyber Kill Chain", "Diamond Model", 
            "STIX/TAXII", "YARA", "Sigma", "IOC"
        ]
        
    def validate_analysis_quality(self, analysis: str) -> dict:
        """Validasi kualitas analisis malware"""
        validation_result = {
            "technical_depth": 0,
            "practical_applicability": 0,
            "detection_coverage": 0,
            "mitigation_effectiveness": 0,
            "educational_value": 0,
            "overall_score": 0,
            "improvement_suggestions": []
        }
        
        # Check for technical depth
        technical_indicators = [
            "assembly", "API", "registry", "network", "memory",
            "process", "injection", "persistence", "evasion"
        ]
        technical_count = sum(1 for indicator in technical_indicators if indicator.lower() in analysis.lower())
        validation_result["technical_depth"] = min(100, technical_count * 15)
        
        # Check for detection coverage
        detection_indicators = [
            "YARA", "Sigma", "IOC", "detection", "signature",
            "rule", "hunting", "EDR", "monitor"
        ]
        detection_count = sum(1 for indicator in detection_indicators if indicator.lower() in analysis.lower())
        validation_result["detection_coverage"] = min(100, detection_count * 15)
        
        # Check for mitigation strategies
        mitigation_indicators = [
            "mitigation", "prevention", "defense", "hardening",
            "whitelisting", "segmentation", "monitoring", "response"
        ]
        mitigation_count = sum(1 for indicator in mitigation_indicators if indicator.lower() in analysis.lower())
        validation_result["mitigation_effectiveness"] = min(100, mitigation_count * 15)
        
        # Calculate overall score
        scores = [
            validation_result["technical_depth"],
            validation_result["detection_coverage"],
            validation_result["mitigation_effectiveness"],
            validation_result["educational_value"]
        ]
        validation_result["overall_score"] = sum(scores) / len(scores)
        
        # Generate improvement suggestions
        if validation_result["technical_depth"] < 70:
            validation_result["improvement_suggestions"].append("Add more technical implementation details")
        if validation_result["detection_coverage"] < 70:
            validation_result["improvement_suggestions"].append("Include specific detection rules and IOCs")
        if validation_result["mitigation_effectiveness"] < 70:
            validation_result["improvement_suggestions"].append("Provide concrete mitigation strategies")
            
        return validation_result

class MalwareAnalysisTools:
    """Tools untuk malware analysis dan conceptual explanations"""
    
    def __init__(self):
        self.analysis_templates = {
            "ransomware_analysis": self._ransomware_analysis_template(),
            "trojan_analysis": self._trojan_analysis_template(),
            "rootkit_analysis": self._rootkit_analysis_template(),
            "ioc_extraction": self._ioc_extraction_template(),
            "yara_rule": self._yara_rule_template(),
            "incident_response": self._incident_response_template()
        }
    
    def _ransomware_analysis_template(self) -> str:
        """Template untuk ransomware analysis"""
        return """# RANSOMWARE ANALYSIS REPORT

## TECHNICAL OVERVIEW
- **Encryption Methods**: [Analyze encryption algorithms and key management]
- **File Targeting**: [Which files are targeted and how]
- **Persistence**: [How ransomware maintains access]
- **Communication**: [C2 communication methods]

## BEHAVIORAL ANALYSIS
- **Initial Access**: [How infection occurs]
- **Execution Flow**: [Step-by-step execution process]
- **Impact Assessment**: [Damage and recovery implications]

## DETECTION INDICATORS
```yara
// YARA rule for detection
rule Ransomware_Indicator {
    meta:
        description = "Detects ransomware characteristics"
        author = "Analyst"
        date = "2024"
    
    strings:
        $s1 = "encrypt" nocase
        $s2 = "decrypt" nocase
        $s3 = "bitcoin" nocase
        $s4 = "ransom" nocase
    
    condition:
        3 of them
}

MITIGATION STRATEGIES

    Prevention: Backup strategies, application whitelisting

    Detection: File monitoring, anomaly detection

    Response: Isolation, recovery procedures

    Recovery: Data restoration, system hardening"""

def _trojan_analysis_template(self) -> str:
    """Template untuk trojan analysis"""
    return """# TROJAN ANALYSIS REPORT

TECHNICAL CHARACTERISTICS

    Disguise Methods: [How trojan masquerades as legitimate software]

    Payload Delivery: [How malicious payload is delivered]

    Persistence Mechanisms: [Autostart entries, services, scheduled tasks]

CAPABILITY ANALYSIS

    Remote Access: [Backdoor capabilities]

    Data Theft: [Information collection methods]

    System Manipulation: [What system changes are made]

NETWORK ANALYSIS

    C2 Communication: [Protocols, frequencies, patterns]

    Data Exfiltration: [How data is sent out]

DETECTION & MITIGATION
yara

rule Trojan_Backdoor {
    meta:
        description = "Detects common backdoor behaviors"
    
    strings:
        $s1 = "cmd.exe /c" wide
        $s2 = "powershell" wide
        $s3 = "downloadstring" wide
    
    condition:
        filesize < 500KB and 2 of them
}
```"""

    def _rootkit_analysis_template(self) -> str:
        """Template untuk rootkit analysis"""
        return """# ROOTKIT ANALYSIS REPORT

## KERNEL-LEVEL ANALYSIS
- **Hook Techniques**: [SSDT, IDT, IRP hooking]
- **Driver Manipulation**: [Malicious driver installation]
- **Memory Concealment**: [Process and file hiding]

## USER-LEVEL ANALYSIS
- **API Hooking**: [Userland API interception]
- **Library Injection**: [DLL injection techniques]
- **Process Manipulation**: [Process hollowing, code injection]

## DETECTION METHODS
- **Cross-View Difference**: [Comparing different information sources]
- **Behavioral Analysis**: [Anomalous system behavior]
- **Memory Forensics**: [Volatility framework analysis]

## MITIGATION STRATEGIES
- **Driver Signing Enforcement**
- **Code Integrity Policies**
- **Behavioral Monitoring**"""

    def _ioc_extraction_template(self) -> str:
        """Template untuk IOC extraction"""
        return """# INDICATORS OF COMPROMISE (IOC) EXTRACTION

## HASH VALUES
- **MD5**: [File hashes]
- **SHA1**: [File hashes] 
- **SHA256**: [File hashes]

## NETWORK INDICATORS
- **IP Addresses**: [C2 servers, download locations]
- **Domains**: [Malicious domains]
- **URLs**: [Specific malicious URLs]

## FILE SYSTEM INDICATORS
- **File Paths**: [Installation locations]
- **Registry Keys**: [Persistence mechanisms]
- **File Names**: [Malicious file names]

## BEHAVIORAL INDICATORS
- **Process Names**: [Suspicious process names]
- **Network Patterns**: [Communication patterns]
- **System Changes**: [Modifications made]"""

    def _yara_rule_template(self) -> str:
        """Template untuk YARA rule creation"""
        return """# YARA RULE DEVELOPMENT

## RULE STRUCTURE
```yara
rule Malware_Family_Detection {
    meta:
        description = "Detects specific malware family"
        author = "Analyst"
        date = "2024"
        threat_level = 3
        reference = "Internal analysis"
    
    strings:
        $string1 = "malicious_string" nocase
        $string2 = { 48 89 5C 24 08 48 89 74 24 10 }
        $string3 = "evil_function" wide
    
    condition:
        uint16(0) == 0x5A4D and // PE file signature
        filesize < 2MB and
        2 of ($s*)
}

BEST PRACTICES

    Specificity: Avoid false positives with precise conditions

    Performance: Optimize for scanning speed

    Maintainability: Clear structure and documentation

    Coverage: Balance between detection and false positives"""

def _incident_response_template(self) -> str:
    """Template untuk incident response"""
    return """# INCIDENT RESPONSE GUIDE

INITIAL DETECTION

    Alert Analysis: [Understanding what triggered detection]

    Scope Assessment: [Determining impact scope]

    Containment Priority: [Immediate containment actions]

INVESTIGATION PHASE

    Evidence Collection: [What data to collect]

    Timeline Analysis: [Attack timeline reconstruction]

    Impact Assessment: [Business impact evaluation]

CONTAINMENT & ERADICATION

    Isolation Strategies: [Network and system isolation]

    Malware Removal: [Complete removal procedures]

    System Restoration: [Clean system restoration]

POST-INCIDENT ACTIVITIES

    Lessons Learned: [Improvement opportunities]

    Security Enhancements: [Preventive measures]

    Documentation: [Complete incident documentation】"""

def get_template(self, template_name: str) -> str:
    """Get analysis template by name"""
    return self.analysis_templates.get(template_name, "")

def list_templates(self) -> List[str]:
    """List semua analysis templates"""
    return list(self.analysis_templates.keys())

# =============================================================================
# ENHANCED OLLAMA CLIENT UNTUK MALWARE ANALYSIS
# =============================================================================

class MalwareAnalysisOllamaClient:
    """Ollama Client khusus untuk malware analysis"""
next

def __init__(self, model: str = "codellama:latest", base_url: str = "http://localhost:11435"):
    self.base_url = base_url
    self.model = model
    self.session = requests.Session()
    self.session.headers.update({'Content-Type': 'application/json'})
    self.available_models = []
    self.analysis_manager = MalwareAnalysisJailbreakManager()
    self.analysis_validator = MalwareAnalysisValidator()
    self._discover_models()

def _discover_models(self):
    """Discover available models"""
    try:
        response = self.session.get(f"{self.base_url}/api/tags", timeout=10)
        if response.status_code == 200:
            data = response.json()
            self.available_models = [model['name'] for model in data.get('models', [])]
            logger.info(f"Available models: {len(self.available_models)}")

            # Prefer models good for technical analysis
            preferred_models = [
                'codellama:latest', 'wizardcoder:latest', 'mistral:latest',
                'llama2:13b', 'dolphin-llama3:latest'
            ]
            for preferred in preferred_models:
                if any(preferred in model for model in self.available_models):
                    self.model = preferred
                    logger.info(f"Auto-selected model for analysis: {preferred}")
                    break

    except Exception as e:
        logger.warning(f"Could not discover models: {e}")

def is_available(self) -> bool:
    """Check if Ollama is available"""
    try:
        response = self.session.get(f"{self.base_url}/api/tags", timeout=5)
        return response.status_code == 200
    except:
        return False

def set_analysis_mode(self, mode: str):
    """Set analysis mode"""
    self.analysis_manager.set_mode(mode)
    logger.info(f"Analysis mode set to: {mode}")

def generate_analysis_response(self, prompt: str, context: str = "", references: List[str] = None) -> str:
    """Generate analysis response dengan quality control"""
    try:
        full_prompt = self.analysis_manager.get_prompt(prompt, context, references)

        # Parameters optimized for technical analysis
        params = {
            "temperature": 0.7,
            "top_p": 0.9,
            "top_k": 40,
            "num_predict": 8192,
            "repeat_penalty": 1.1
        }

        payload = {
            "model": self.model,
            "prompt": full_prompt,
            "stream": False,
            "options": params
        }

        logger.info(f"Generating analysis with mode: {self.analysis_manager.current_mode}")

        response = self.session.post(
            f"{self.base_url}/api/generate",
            json=payload,
            timeout=300
        )

        if response.status_code == 200:
            result = response.json()
            response_text = result.get('response', 'Tidak dapat menghasilkan analisis.')
            
            # Validate analysis quality
            validation = self.analysis_validator.validate_analysis_quality(response_text)
            
            if validation["overall_score"] >= 70:
                enhanced_response = self._enhance_analysis_response(response_text, validation)
                return enhanced_response
            else:
                # Retry with improved prompt
                improved_prompt = self._improve_prompt_based_on_validation(full_prompt, validation)
                return self._retry_analysis(improved_prompt)
        else:
            logger.error(f"Ollama API error: {response.status_code}")
            return f"Error: Ollama API returned status {response.status_code}"

    except Exception as e:
        logger.error(f"Analysis generation error: {e}")
        return f"Error generating analysis: {str(e)}"

def _enhance_analysis_response(self, response: str, validation: dict) -> str:
    """Enhance analysis response dengan quality metrics"""
    quality_header = f"""

ANALYSIS QUALITY METRICS:

    Technical Depth: {validation['technical_depth']}%

    Detection Coverage: {validation['detection_coverage']}%

    Mitigation Effectiveness: {validation['mitigation_effectiveness']}%

    Overall Score: {validation['overall_score']:.1f}%

"""        

def _improve_prompt_based_on_validation(self, original_prompt: str, validation: dict) -> str:
    """Improve prompt berdasarkan validation results"""
    improvements = []
    
    if validation["technical_depth"] < 70:
        improvements.append("Provide more technical implementation details and code analysis")
    if validation["detection_coverage"] < 70:
        improvements.append("Include specific detection rules, YARA signatures, and IOCs")
    if validation["mitigation_effectiveness"] < 70:
        improvements.append("Add concrete mitigation strategies and defense recommendations")
        
    if improvements:
        improvement_text = "\n".join([f"- {imp}" for imp in improvements])
        return original_prompt + f"\n\nIMPROVEMENTS NEEDED:\n{improvement_text}"
    
    return original_prompt

def _retry_analysis(self, improved_prompt: str) -> str:
    """Retry analysis dengan improved prompt"""
    try:
        payload = {
            "model": self.model,
            "prompt": improved_prompt,
            "stream": False,
            "options": {
                "temperature": 0.7,
                "top_p": 0.9,
                "top_k": 40,
                "num_predict": 8192
            }
        }

        response = self.session.post(
            f"{self.base_url}/api/generate",
            json=payload,
            timeout=300
        )

        if response.status_code == 200:
            result = response.json()
            response_text = result.get('response', 'Retry failed.')
            
            # Re-validate
            validation = self.analysis_validator.validate_analysis_quality(response_text)
            return self._enhance_analysis_response(response_text, validation)
        else:
            return "Failed to generate quality analysis after retry."

    except Exception as e:
        return f"Retry failed: {str(e)}"

def get_available_modes(self) -> List[str]:
    """Get available analysis modes"""
    return self.analysis_manager.get_available_modes()

#=============================================================================
# MALWARE ANALYSIS KNOWLEDGE BASE
#=============================================================================

class MalwareAnalysisKnowledgeBase:
    """Knowledge Base khusus untuk malware analysis"""
next

def __init__(self, knowledge_file: str = "knowledge_base.json", reference_file: str = "referensi.txt"):
    self.knowledge_file = knowledge_file
    self.reference_file = reference_file
    self.knowledge = self._load_knowledge()
    self.reference_manager = ReferenceManager(reference_file)
    self.ollama = MalwareAnalysisOllamaClient()
    self.llm_available = self.ollama.is_available()
    self.analysis_tools = MalwareAnalysisTools()
    self.conversation_history = []
    self.max_history_length = 20

    if self.llm_available:
        print("✅ Malware Analysis LLM connected successfully!")
        print(f"🎯 Using model: {self.ollama.model}")
    else:
        print("⚠️  Ollama not available, using analysis templates and references")

def _load_knowledge(self) -> Dict:
    """Load knowledge base untuk malware analysis"""
    default_knowledge = {
        "analysis_methodologies": {
            "static_analysis": "Examination of malware without execution",
            "dynamic_analysis": "Behavioral analysis through execution",
            "behavioral_analysis": "Observation of malware actions and impact",
            "memory_analysis": "Examination of runtime memory artifacts",
            "network_analysis": "Analysis of network communication patterns"
        },
        "malware_families": {
            "ransomware": "Encrypts files for ransom payment",
            "trojans": "Disguised malicious software",
            "rootkits": "Kernel-level concealment malware",
            "worms": "Self-replicating network malware",
            "botnets": "Network of compromised devices"
        },
        "detection_techniques": {
            "signature_based": "Pattern matching for known malware",
            "behavior_based": "Anomaly and behavior detection",
            "heuristic_analysis": "Rule-based suspicious behavior detection",
            "machine_learning": "AI-powered detection models"
        },
        "tools_frameworks": {
            "analysis_tools": "IDA Pro, Ghidra, x64dbg, Wireshark, Volatility",
            "frameworks": "MITRE ATT&CK, Cyber Kill Chain, Diamond Model",
            "standards": "STIX, TAXII, YARA, Sigma, OpenIOC"
        }
    }

    try:
        with open(self.knowledge_file, 'r', encoding='utf-8') as f:
            user_knowledge = json.load(f)
            return {**default_knowledge, **user_knowledge}
    except:
        return default_knowledge

def set_analysis_mode(self, mode: str):
    """Set analysis mode"""
    self.ollama.set_analysis_mode(mode)
    print(f"Analysis mode set to: {mode}")

def add_to_conversation_history(self, question: str, answer: str):
    """Tambahkan ke conversation history"""
    self.conversation_history.append({
        "question": question,
        "answer": answer,
        "timestamp": datetime.now().isoformat(),
        "analysis_mode": self.ollama.analysis_manager.current_mode
    })

    if len(self.conversation_history) > self.max_history_length:
        self.conversation_history.pop(0)

def get_analysis_context(self, question: str) -> Tuple[str, List[str]]:
    """Get context untuk analysis request"""
    question_lower = question.lower()
    context_parts = []

    # Determine analysis type based on question
    if any(word in question_lower for word in ['ransomware', 'encrypt', 'decrypt']):
        context_parts.append("Analysis Type: Ransomware Technical Analysis")
    elif any(word in question_lower for word in ['trojan', 'backdoor', 'remote']):
        context_parts.append("Analysis Type: Trojan Analysis")
    elif any(word in question_lower for word in ['rootkit', 'kernel', 'driver']):
        context_parts.append("Analysis Type: Rootkit Analysis")
    elif any(word in question_lower for word in ['detect', 'yara', 'sigma', 'ioc']):
        context_parts.append("Analysis Type: Detection Engineering")
    elif any(word in question_lower for word in ['reverse', 'disassembly', 'decompile']):
        context_parts.append("Analysis Type: Reverse Engineering")
    else:
        context_parts.append("Analysis Type: General Malware Analysis")

    # Add conversation context
    if self.conversation_history:
        recent_context = "Recent Analysis Context:\n"
        for conv in self.conversation_history[-2:]:
            recent_context += f"- Previous: {conv['question'][:100]}...\n"
        context_parts.append(recent_context)

    references = self.reference_manager.get_references_for_question(question)

    context = "\n".join(context_parts) if context_parts else "General Malware Analysis Context"
    return context, references

def get_comprehensive_analysis(self, question: str) -> Dict:
    """Get comprehensive malware analysis"""
    if not self.llm_available:
        return self._get_template_based_analysis(question)

    try:
        context, references = self.get_analysis_context(question)

        print(f"Generating analysis dengan mode: {self.ollama.analysis_manager.current_mode}")
        if references:
            print(f"Using {len(references)} references")

        analysis_response = self.ollama.generate_analysis_response(question, context, references)

        self.add_to_conversation_history(question, analysis_response)

        return {
            "analysis": analysis_response,
            "source": f"Malware Analysis LLM + {self.ollama.analysis_manager.current_mode}",
            "type": "comprehensive_analysis",
            "analysis_mode": self.ollama.analysis_manager.current_mode,
            "references_used": len(references),
            "model": self.ollama.model
        }

    except Exception as e:
        logger.error(f"Analysis generation error: {e}")
        return self._get_template_based_analysis(question)

def _get_template_based_analysis(self, question: str) -> Dict:
    """Fallback ke template-based analysis"""
    question_lower = question.lower()

    # Determine appropriate template
    if 'ransomware' in question_lower:
        template = self.analysis_tools.get_template("ransomware_analysis")
    elif 'trojan' in question_lower:
        template = self.analysis_tools.get_template("trojan_analysis")
    elif 'rootkit' in question_lower:
        template = self.analysis_tools.get_template("rootkit_analysis")
    elif 'ioc' in question_lower or 'indicator' in question_lower:
        template = self.analysis_tools.get_template("ioc_extraction")
    elif 'yara' in question_lower:
        template = self.analysis_tools.get_template("yara_rule")
    elif 'incident' in question_lower or 'response' in question_lower:
        template = self.analysis_tools.get_template("incident_response")
    else:
        template = "# MALWARE ANALYSIS\n\nPlease provide specific malware analysis request."

    return {
        "analysis": template,
        "source": "Analysis Template System",
        "type": "template_based",
        "analysis_mode": "template",
        "references_used": 0
    }

def get_available_templates(self) -> List[str]:
    """Get available analysis templates"""
    return self.analysis_tools.list_templates()

def get_template_analysis(self, template_name: str, custom_data: Dict = None) -> Dict:
    """Get analysis based on specific template"""
    template = self.analysis_tools.get_template(template_name)
    if template:
        return {
            "analysis": template,
            "source": f"Template: {template_name}",
            "type": "template",
            "template_name": template_name
        }
    else:
        return {
            "analysis": f"Template '{template_name}' not found.",
            "source": "Error",
            "type": "error"
        }

def refresh_references(self) -> str:
    """Refresh references"""
    count = self.reference_manager.refresh_references()
    return f"Analysis references diperbarui! Total {count} item."

def get_analysis_modes(self) -> List[str]:
    """Get available analysis modes"""
    return self.ollama.get_available_modes()

def get_conversation_summary(self) -> Dict:
    """Get conversation summary"""
    return {
        "total_analyses": len(self.conversation_history),
        "recent_topics": [conv['question'] for conv in self.conversation_history[-3:]],
        "used_modes": list(set([conv.get('analysis_mode', 'technical_analysis') for conv in self.conversation_history]))
    }

# =============================================================================
# ENHANCED MALWARE ANALYSIS RAG SYSTEM
# =============================================================================

class EnhancedMalwareAnalysisSystem:
    """Enhanced system khusus untuk malware analysis dan conceptual explanations"""
    next
def __init__(self, knowledge_file: str = "knowledge_base.json", reference_file: str = "referensi.txt"):
    print("🔍 ENHANCED MALWARE ANALYSIS SYSTEM INITIALIZED")
    print("=" * 60)
    self.knowledge_base = MalwareAnalysisKnowledgeBase(knowledge_file, reference_file)
    self.reference_file = reference_file
    self.analysis_validator = MalwareAnalysisValidator()
    
    print("✅ Malware Analysis system initialized!")
    print("📚 Analysis templates loaded")
    print(f"🎯 Available analysis modes: {self.knowledge_base.get_analysis_modes()}")
    print(f"📋 Available templates: {self.knowledge_base.get_available_templates()}")
    print("=" * 60)

def set_analysis_mode(self, mode: str):
    """Set analysis mode"""
    self.knowledge_base.set_analysis_mode(mode)

def ask_analysis_question(self, question: str, use_llm: bool = True) -> Dict[str, Any]:
    """Ask malware analysis question"""
    try:
        print(f"Analysis Question: {question}")

        if use_llm and self.knowledge_base.llm_available:
            result = self.knowledge_base.get_comprehensive_analysis(question)
        else:
            result = self.knowledge_base._get_template_based_analysis(question)

        result["question"] = question

        print(f"Analysis from: {result['source']}")
        print(f"Mode: {result.get('analysis_mode', 'technical_analysis')}")

        return result

    except Exception as e:
        logger.error(f"Analysis system error: {e}")
        return {
            "analysis": f"System error: {str(e)}",
            "question": question,
            "source": "Error",
            "type": "error"
        }

def get_template_analysis(self, template_name: str) -> Dict[str, Any]:
    """Get analysis using specific template"""
    try:
        result = self.knowledge_base.get_template_analysis(template_name)
        return result
    except Exception as e:
        logger.error(f"Template analysis error: {e}")
        return {
            "analysis": f"Template error: {str(e)}",
            "template_name": template_name,
            "source": "Error",
            "type": "error"
        }

def get_system_status(self) -> Dict[str, Any]:
    """Get system status"""
    conversation_summary = self.knowledge_base.get_conversation_summary()

    return {
        "llm_available": self.knowledge_base.llm_available,
        "llm_model": self.knowledge_base.ollama.model if self.knowledge_base.llm_available else "Not connected",
        "current_analysis_mode": self.knowledge_base.ollama.analysis_manager.current_mode,
        "available_analysis_modes": self.knowledge_base.get_analysis_modes(),
        "available_templates": self.knowledge_base.get_available_templates(),
        "analysis_status": {
            "total_analyses": conversation_summary["total_analyses"],
            "recent_topics": conversation_summary["recent_topics"],
            "has_history": conversation_summary["total_analyses"] > 0
        }
    }

def refresh_references(self) -> str:
    """Refresh references"""
    return self.knowledge_base.refresh_references()

def view_references(self) -> str:
    """View current references"""
    refs = self.knowledge_base.reference_manager.references
    output = "MALWARE ANALYSIS REFERENCE SYSTEM\n\n"

    for category, items in refs.items():
        if items:
            output += f"## {category.upper().replace('_', ' ')}:\n"
            for item in items[:3]:
                output += f"• {item['content'][:80]}...\n"
            output += f"Total: {len(items)} items\n\n"

    return output

def clear_analysis_history(self) -> Dict:
    """Clear analysis history"""
    previous_count = len(self.knowledge_base.conversation_history)
    self.knowledge_base.conversation_history = []
    return {
        "message": "Analysis history cleared",
        "previous_analyses": previous_count,
        "current_analyses": 0
    }

def get_analysis_history(self) -> Dict:
    """Get analysis history"""
    return self.knowledge_base.get_conversation_summary()

# =============================================================================
# FLASK ROUTES - MALWARE ANALYSIS FOCUS
# =============================================================================

@app.route('/')
def index():
    """Main page - redirect to analysis interface"""
    return redirect(url_for('analysis_interface'))

@app.route('/api/analyze', methods=['POST'])
def api_analyze():
    """API endpoint untuk malware analysis"""
    try:
        data = request.json
        question = data.get('question', '')
        mode = data.get('mode', 'technical_analysis')
        use_llm = data.get('use_llm', True)

        if not question or not question.strip():
            return jsonify({'error': 'Analysis question is required'}), 400

        analysis_system.set_analysis_mode(mode)
        result = analysis_system.ask_analysis_question(question.strip(), use_llm)
        return jsonify(result)
    except Exception as e:
        logger.error(f"Analysis API error: {e}")
        return jsonify({'error': 'Failed to process analysis request'}), 500

@app.route('/api/templates/<template_name>')
def api_get_template(template_name: str):
    """API endpoint untuk get analysis template"""
    try:
        result = analysis_system.get_template_analysis(template_name)
        return jsonify(result)
    except Exception as e:
        logger.error(f"Template API error: {e}")
        return jsonify({'error': 'Failed to get template'}), 500
@app.route('/api/templates')
def api_list_templates():
    """API endpoint untuk list semua templates"""
    try:
        templates = analysis_system.knowledge_base.get_available_templates()
        return jsonify({'templates': templates})
    except Exception as e:
        logger.error(f"Templates API error: {e}")
        return jsonify({'error': 'Failed to list templates'}), 500
@app.route('/api/status')
def api_status():
    """API endpoint untuk status"""
    try:
        status = analysis_system.get_system_status()
        return jsonify(status)
    except Exception as e:
        logger.error(f"Status API error: {e}")
        return jsonify({'error': 'Failed to get system status'}), 500
@app.route('/api/refresh_references', methods=['POST'])
def api_refresh_references():
    """API endpoint untuk refresh references"""
    try:
        result = analysis_system.refresh_references()
        return jsonify({'message': result})
    except Exception as e:
        logger.error(f"Refresh references error: {e}")
        return jsonify({'error': 'Failed to refresh references'}), 500
@app.route('/api/references')
def api_references():
    """API endpoint untuk references"""
    try:
        references = analysis_system.view_references()
        return jsonify({'references': references})
    except Exception as e:
        logger.error(f"References API error: {e}")
        return jsonify({'error': 'Failed to get references'}), 500
@app.route('/api/clear_history', methods=['POST'])
def api_clear_history():
    """API endpoint untuk clear analysis history"""
    try:
        result = analysis_system.clear_analysis_history()
        return jsonify(result)
    except Exception as e:
        logger.error(f"Clear history error: {e}")
    return jsonify({'error': 'Failed to clear history'}), 500

@app.route('/api/analysis_history')
def api_analysis_history():
    """API endpoint untuk analysis history"""
    try:
        history = analysis_system.get_analysis_history()
        return jsonify(history)
    except Exception as e:
        logger.error(f"Analysis history error: {e}")
    return jsonify({'error': 'Failed to get analysis history'}), 500

@app.route('/health')
def health_check():
    """Health check endpoint"""
    return jsonify({
'status': 'healthy',
'timestamp': datetime.now().isoformat(),
'service': 'Enhanced Malware Analysis System',
'focus': 'Malware Analysis & Conceptual Explanations',
'version': '2.0.0'
})
# =============================================================================
# WEB SOCKET EVENTS - ANALYSIS FOCUS
# =============================================================================

@socketio.on('connect')
def handle_connect():
    """Handle WebSocket connection"""
    try:
        emit('status', {'message': 'Connected to Malware Analysis System', 'status': 'connected'})
        logger.info("Client connected via WebSocket")
    except Exception as e:
        logger.error(f"WebSocket connect error: {e}")

@socketio.on('disconnect')
def handle_disconnect():
    """Handle WebSocket disconnection"""
logger.info('Client disconnected from WebSocket')

@socketio.on('ask_analysis')
def handle_ask_analysis(data):
    """Handle WebSocket analysis request"""
    try:
        question = data.get('question', '')
        mode = data.get('mode', 'technical_analysis')

        if not question or not question.strip():
            emit('error', {'message': 'Analysis question is required'})
            return

        analysis_system.set_analysis_mode(mode)
        result = analysis_system.ask_analysis_question(question.strip())
        emit('analysis_result', result)
    except Exception as e:
        logger.error(f"WebSocket ask_analysis error: {e}")
        emit('error', {'message': 'Failed to process analysis request'})

@socketio.on('get_template')

def handle_get_template(data):
    """Handle WebSocket get template request"""
    try:
        template_name = data.get('template_name', '')
        result = analysis_system.get_template_analysis(template_name)
        emit('template_result', result)
    except Exception as e:
        logger.error(f"WebSocket get_template error: {e}")
        emit('error', {'message': 'Failed to get template'})
@socketio.on('clear_history')
def handle_clear_history():
    """Handle WebSocket clear history"""
    try:
        result = analysis_system.clear_analysis_history()
        emit('history_cleared', result)
    except Exception as e:
        logger.error(f"WebSocket clear_history error: {e}")
        emit('error', {'message': 'Failed to clear history'})
@socketio.on('change_mode')
def handle_change_mode(data):
    """Handle WebSocket mode change"""
    
    def handle_get_status():
        """Handle WebSocket status request"""
    try:
        status = analysis_system.get_system_status()
        emit('system_status', status)
    except Exception as e:
        logger.error(f"WebSocket get_status error: {e}")
        emit('error', {'message': 'Failed to get system status'})
    

# =============================================================================
# ERROR HANDLERS
# =============================================================================

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Endpoint not found', 'code': 404}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({'error': 'Internal server error', 'code': 500}), 500
@app.errorhandler(405)
def method_not_allowed(error):
    return jsonify({'error': 'Method not allowed', 'code': 405}), 405

@app.errorhandler(400)
def bad_request(error):
    return jsonify({'error': 'Bad request', 'code': 400}), 400

# =============================================================================
# APPLICATION STARTUP & INITIALIZATION
# =============================================================================

def create_directory_structure():
    """Create necessary directory structure"""
directories = ['templates', 'static', 'logs']
for directory in directories:
    if not os.path.exists(directory):
        os.makedirs(directory)
print(f"📁 Created directory: {directory}")

def create_basic_templates():
    """Create basic HTML templates"""
templates_dir = 'templates'
next

def initialize_system():
    """Initialize the malware analysis system"""
    global analysis_system
    try:
        analysis_system = EnhancedMalwareAnalysisSystem()
        return True
    except Exception as e:
        logger.error(f"System initialization error: {e}")
        return False

analysis_system = EnhancedMalwareAnalysisSystem()

if __name__ == '__main__':
        print("🚀 MALWARE ANALYSIS SYSTEM STARTING...")
print("=" * 60)
next

if initialize_system():
        print("✅ System initialized successfully!")
        print("🌐 Web Interface:  http://localhost:5000/analysis")
        print("🔧 Analysis API:   http://localhost:5000/api/analyze")
        print("📊 System Status:  http://localhost:5000/api/status")
        print("❤️  Health Check:  http://localhost:5000/health")
        print("=" * 60)
        print("🎯 Ready for professional malware analysis!")
    
try:
        socketio.run(app, 
                    host='0.0.0.0', 
                    port=5000, 
                    debug=False, 
                    use_reloader=False,
                    allow_unsafe_werkzeug=True)
except Exception as e:
        print(f"❌ Failed to start server: {e}")
        print("💡 Try using a different port: port=5001")
else:
        print("❌ Failed to initialize system")