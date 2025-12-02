#!/usr/bin/env python3
"""
Build Team Setup Script
This script demonstrates how to build and configure a team using the ChatDev framework.
"""
import os
import sys
import json
import traceback
from datetime import datetime

root = os.path.dirname(__file__)
sys.path.append(root)

from camel.typing import ModelType
from chatdev.chat_chain import ChatChain


class TeamBuilder:
    """
    A helper class to build and setup a team using ChatDev framework
    """
    
    def __init__(self, log_file="team_setup_log.txt"):
        self.log_file = log_file
        self.logs = []
        self.start_time = datetime.now()
        
    def log_step(self, step_num, title, description, status="Success", details=""):
        """
        Log a step in the team building process
        """
        log_entry = {
            "step": step_num,
            "title": title,
            "timestamp": datetime.now().isoformat(),
            "description": description,
            "status": status,
            "details": details
        }
        self.logs.append(log_entry)
        
        message = f"\n{'='*60}\nSTEP {step_num}: {title}\n{'='*60}\n"
        message += f"Description: {description}\n"
        message += f"Status: {status}\n"
        if details:
            message += f"Details:\n{details}\n"
        message += f"Timestamp: {log_entry['timestamp']}\n"
        
        print(message)
        return message
    
    def save_logs(self):
        """
        Save all logs to file
        """
        with open(self.log_file, 'w', encoding='utf-8') as f:
            for log_entry in self.logs:
                f.write(f"\n{'='*60}\n")
                f.write(f"STEP {log_entry['step']}: {log_entry['title']}\n")
                f.write(f"{'='*60}\n")
                f.write(f"Description: {log_entry['description']}\n")
                f.write(f"Status: {log_entry['status']}\n")
                if log_entry['details']:
                    f.write(f"Details:\n{log_entry['details']}\n")
                f.write(f"Timestamp: {log_entry['timestamp']}\n")
    
    def get_config(self, company):
        """
        Load configuration files for ChatChain
        """
        config_dir = os.path.join(root, "CompanyConfig", company)
        default_config_dir = os.path.join(root, "CompanyConfig", "Default")

        config_files = [
            "ChatChainConfig.json",
            "PhaseConfig.json",
            "RoleConfig.json"
        ]

        config_paths = []

        for config_file in config_files:
            company_config_path = os.path.join(config_dir, config_file)
            default_config_path = os.path.join(default_config_dir, config_file)

            if os.path.exists(company_config_path):
                config_paths.append(company_config_path)
            else:
                config_paths.append(default_config_path)

        return tuple(config_paths)


def build_team():
    """
    Main function to build a team using ChatDev framework
    """
    
    builder = TeamBuilder()
    all_logs = []
    
    try:
        # STEP 1: Initialize Team Builder
        print(builder.log_step(
            1, 
            "Initialize Team Builder",
            "Create TeamBuilder instance and prepare for team setup",
            "Success",
            f"TeamBuilder initialized at {builder.start_time.isoformat()}"
        ))
        all_logs.append(builder.logs[-1])
        
        # STEP 2: Load Configuration Files
        step = 2
        try:
            config_path, config_phase_path, config_role_path = builder.get_config("Default")
            
            details = f"Configuration files loaded:\n"
            details += f"  - ChatChainConfig: {config_path}\n"
            details += f"  - PhaseConfig: {config_phase_path}\n"
            details += f"  - RoleConfig: {config_role_path}\n"
            
            print(builder.log_step(
                step,
                "Load Configuration Files",
                "Load the three main configuration files for ChatChain setup",
                "Success",
                details
            ))
            all_logs.append(builder.logs[-1])
        except Exception as e:
            error_details = f"Error: {str(e)}\n{traceback.format_exc()}"
            print(builder.log_step(
                step,
                "Load Configuration Files",
                "Load the three main configuration files for ChatChain setup",
                "Failed",
                error_details
            ))
            all_logs.append(builder.logs[-1])
            raise
        
        # STEP 3: Parse Configuration Content
        step = 3
        try:
            with open(config_path, 'r', encoding='utf-8') as f:
                chat_chain_config = json.load(f)
            with open(config_phase_path, 'r', encoding='utf-8') as f:
                phase_config = json.load(f)
            with open(config_role_path, 'r', encoding='utf-8') as f:
                role_config = json.load(f)
            
            details = f"Configuration content parsed successfully:\n"
            details += f"  - ChatChainConfig keys: {list(chat_chain_config.keys())}\n"
            details += f"  - PhaseConfig phases: {list(phase_config.keys())}\n"
            details += f"  - RoleConfig roles: {list(role_config.keys())}\n"
            
            print(builder.log_step(
                step,
                "Parse Configuration Content",
                "Parse JSON configuration files to extract team and process setup",
                "Success",
                details
            ))
            all_logs.append(builder.logs[-1])
        except Exception as e:
            error_details = f"Error: {str(e)}\n{traceback.format_exc()}"
            print(builder.log_step(
                step,
                "Parse Configuration Content",
                "Parse JSON configuration files",
                "Failed",
                error_details
            ))
            all_logs.append(builder.logs[-1])
            raise
        
        # STEP 4: Extract Team Roster from Configuration
        step = 4
        try:
            recruitments = chat_chain_config.get("recruitments", [])
            
            details = f"Team roster extracted from configuration:\n"
            for i, role in enumerate(recruitments, 1):
                details += f"  {i}. {role}\n"
            details += f"\nTotal team members: {len(recruitments)}"
            
            print(builder.log_step(
                step,
                "Extract Team Roster",
                "Extract all roles that will be recruited for the team",
                "Success",
                details
            ))
            all_logs.append(builder.logs[-1])
        except Exception as e:
            error_details = f"Error: {str(e)}\n{traceback.format_exc()}"
            print(builder.log_step(
                step,
                "Extract Team Roster",
                "Extract team roles from configuration",
                "Failed",
                error_details
            ))
            all_logs.append(builder.logs[-1])
            raise
        
        # STEP 5: Validate Role Configurations
        step = 5
        try:
            validation_details = "Validating role configurations:\n"
            missing_roles = []
            
            for role in recruitments:
                if role in role_config:
                    validation_details += f"  ✓ {role}: FOUND (prompt length: {len(role_config[role])} lines)\n"
                else:
                    validation_details += f"  ✗ {role}: MISSING\n"
                    missing_roles.append(role)
            
            if missing_roles:
                print(builder.log_step(
                    step,
                    "Validate Role Configurations",
                    "Validate that all recruited roles have configuration",
                    "Partial",
                    validation_details
                ))
            else:
                print(builder.log_step(
                    step,
                    "Validate Role Configurations",
                    "Validate that all recruited roles have configuration",
                    "Success",
                    validation_details
                ))
            all_logs.append(builder.logs[-1])
        except Exception as e:
            error_details = f"Error: {str(e)}\n{traceback.format_exc()}"
            print(builder.log_step(
                step,
                "Validate Role Configurations",
                "Validate role configurations",
                "Failed",
                error_details
            ))
            all_logs.append(builder.logs[-1])
            raise
        
        # STEP 6: Verify Process Chain Configuration
        step = 6
        try:
            chain = chat_chain_config.get("chain", [])
            
            details = "Process chain extracted:\n"
            for i, phase_item in enumerate(chain, 1):
                phase = phase_item.get('phase', 'Unknown')
                phase_type = phase_item.get('phaseType', 'Unknown')
                details += f"  {i}. {phase} ({phase_type})\n"
            
            details += f"\nTotal phases: {len(chain)}"
            
            print(builder.log_step(
                step,
                "Verify Process Chain Configuration",
                "Extract and verify the execution chain of phases",
                "Success",
                details
            ))
            all_logs.append(builder.logs[-1])
        except Exception as e:
            error_details = f"Error: {str(e)}\n{traceback.format_exc()}"
            print(builder.log_step(
                step,
                "Verify Process Chain Configuration",
                "Verify process chain",
                "Failed",
                error_details
            ))
            all_logs.append(builder.logs[-1])
            raise
        
        # STEP 7: Extract Team Configuration Parameters
        step = 7
        try:
            config_params = {
                "clear_structure": chat_chain_config.get("clear_structure", "True"),
                "gui_design": chat_chain_config.get("gui_design", "True"),
                "git_management": chat_chain_config.get("git_management", "False"),
                "incremental_develop": chat_chain_config.get("incremental_develop", "False"),
                "with_memory": chat_chain_config.get("with_memory", "False"),
                "self_improve": chat_chain_config.get("self_improve", "False"),
                "web_spider": chat_chain_config.get("web_spider", "False"),
            }
            
            details = "Team configuration parameters:\n"
            for key, value in config_params.items():
                details += f"  - {key}: {value}\n"
            
            print(builder.log_step(
                step,
                "Extract Team Configuration Parameters",
                "Extract all configuration parameters for team behavior",
                "Success",
                details
            ))
            all_logs.append(builder.logs[-1])
        except Exception as e:
            error_details = f"Error: {str(e)}\n{traceback.format_exc()}"
            print(builder.log_step(
                step,
                "Extract Team Configuration Parameters",
                "Extract configuration parameters",
                "Failed",
                error_details
            ))
            all_logs.append(builder.logs[-1])
            raise
        
        # STEP 8: Create ChatChain Instance
        step = 8
        try:
            model_type = ModelType.GPT_3_5_TURBO
            
            chat_chain = ChatChain(
                config_path=config_path,
                config_phase_path=config_phase_path,
                config_role_path=config_role_path,
                task_prompt="Develop a simple calculator application",
                project_name="SimpleCalculator",
                org_name="TestOrg",
                model_type=model_type,
                code_path=""
            )
            
            details = f"ChatChain instance created successfully:\n"
            details += f"  - Task: {chat_chain.task_prompt_raw}\n"
            details += f"  - Project: {chat_chain.project_name}\n"
            details += f"  - Organization: {chat_chain.org_name}\n"
            details += f"  - Model: {model_type}\n"
            details += f"  - Log file: {chat_chain.log_filepath}\n"
            
            print(builder.log_step(
                step,
                "Create ChatChain Instance",
                "Initialize ChatChain with configuration and parameters",
                "Success",
                details
            ))
            all_logs.append(builder.logs[-1])
        except Exception as e:
            error_details = f"Error: {str(e)}\n{traceback.format_exc()}"
            print(builder.log_step(
                step,
                "Create ChatChain Instance",
                "Create ChatChain instance",
                "Failed",
                error_details
            ))
            all_logs.append(builder.logs[-1])
            raise
        
        # STEP 9: Prepare Pre-Processing Phase
        step = 9
        try:
            details = "Pre-processing phase preparation:\n"
            details += f"  - Creating working directory structure\n"
            details += f"  - Initializing logging system\n"
            details += f"  - Setting up ChatEnv\n"
            details += f"  - Log filepath: {chat_chain.log_filepath}\n"
            
            print(builder.log_step(
                step,
                "Prepare Pre-Processing Phase",
                "Prepare the environment for team execution",
                "Ready",
                details
            ))
            all_logs.append(builder.logs[-1])
        except Exception as e:
            error_details = f"Error: {str(e)}\n{traceback.format_exc()}"
            print(builder.log_step(
                step,
                "Prepare Pre-Processing Phase",
                "Prepare pre-processing",
                "Failed",
                error_details
            ))
            all_logs.append(builder.logs[-1])
            raise
        
        # STEP 10: Execute Team Recruitment
        step = 10
        try:
            chat_chain.pre_processing()
            chat_chain.make_recruitment()
            
            recruited_agents = chat_chain.chat_env.roster.agents
            
            details = f"Team recruitment completed successfully:\n"
            for i, agent in enumerate(recruited_agents, 1):
                details += f"  {i}. {agent} ✓ recruited\n"
            details += f"\nTotal agents recruited: {len(recruited_agents)}"
            
            print(builder.log_step(
                step,
                "Execute Team Recruitment",
                "Recruit all team members from the roster",
                "Success",
                details
            ))
            all_logs.append(builder.logs[-1])
        except Exception as e:
            error_details = f"Error: {str(e)}\n{traceback.format_exc()}"
            print(builder.log_step(
                step,
                "Execute Team Recruitment",
                "Execute team recruitment",
                "Failed",
                error_details
            ))
            all_logs.append(builder.logs[-1])
            raise
        
        # STEP 11: Verify Team Structure
        step = 11
        try:
            # Get team info
            team_size = len(chat_chain.chat_env.roster.agents)
            available_phases = len(chat_chain.phases)
            
            details = f"Team structure verification:\n"
            details += f"  - Total team members: {team_size}\n"
            details += f"  - Available phases: {available_phases}\n"
            details += f"  - Team members:\n"
            
            for agent in chat_chain.chat_env.roster.agents:
                details += f"    • {agent}\n"
            
            print(builder.log_step(
                step,
                "Verify Team Structure",
                "Verify the complete team structure and capabilities",
                "Success",
                details
            ))
            all_logs.append(builder.logs[-1])
        except Exception as e:
            error_details = f"Error: {str(e)}\n{traceback.format_exc()}"
            print(builder.log_step(
                step,
                "Verify Team Structure",
                "Verify team structure",
                "Failed",
                error_details
            ))
            all_logs.append(builder.logs[-1])
            raise
        
        # STEP 12: Team Ready Summary
        step = 12
        try:
            details = f"Team building process completed successfully!\n\n"
            details += f"TEAM SUMMARY:\n"
            details += f"{'='*40}\n"
            details += f"Team Size: {team_size} members\n"
            details += f"Available Roles:\n"
            
            for agent in chat_chain.chat_env.roster.agents:
                details += f"  ✓ {agent}\n"
            
            details += f"\nProcess Chain: {len(chain)} phases\n"
            details += f"Status: Ready for execution\n"
            details += f"ChatEnv: Initialized and configured\n"
            
            print(builder.log_step(
                step,
                "Team Building Complete",
                "Team is now ready for task execution",
                "Success",
                details
            ))
            all_logs.append(builder.logs[-1])
            
            # Save logs to file
            builder.logs = all_logs
            builder.save_logs()
            print(f"\n[INFO] Team setup logs saved to: {builder.log_file}")
            
            return True, chat_chain, recruited_agents
            
        except Exception as e:
            error_details = f"Error: {str(e)}\n{traceback.format_exc()}"
            print(builder.log_step(
                step,
                "Team Building Complete",
                "Team is now ready for task execution",
                "Failed",
                error_details
            ))
            all_logs.append(builder.logs[-1])
            builder.logs = all_logs
            builder.save_logs()
            raise
    
    except Exception as e:
        print(f"\n[ERROR] Team building failed: {str(e)}")
        return False, None, None


if __name__ == "__main__":
    print("\n" + "="*60)
    print("ChatDev Team Building Script")
    print("="*60)
    
    success, chat_chain, agents = build_team()
    
    if success:
        print("\n" + "="*60)
        print("✓ Team building successful!")
        print("="*60)
        print(f"Team size: {len(agents)}")
        print(f"Team members: {', '.join(agents)}")
    else:
        print("\n" + "="*60)
        print("✗ Team building failed!")
        print("="*60)
        sys.exit(1)
