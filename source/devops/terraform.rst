Infrastructure as Code with Terraform
=====================================

Infrastructure as code (IaC) describes infrastructure changes in files that
can be reviewed, versioned, tested, and applied consistently. Terraform is
one declarative IaC tool. It uses providers to communicate with platforms,
resources to manage objects, data sources to read existing information, and
state to associate configuration with real infrastructure.

Terraform Workflow
------------------

1. Write configuration in HashiCorp Configuration Language (HCL).
2. Run ``terraform init`` to initialize the directory and install providers
   and modules.
3. Run ``terraform fmt -check`` and ``terraform validate`` for formatting and
   configuration checks.
4. Run ``terraform plan`` to inspect the proposed changes.
5. Review and approve the plan before ``terraform apply`` changes resources.
6. Store state safely and review the next plan when configuration changes.

.. warning::

   ``terraform apply`` can create billable infrastructure or change production
   resources. Read the plan, account and workspace, provider credentials, and
   resource replacements before approving it. ``terraform destroy`` removes
   resources tracked by the selected state; never run it as a cleanup shortcut
   until the target is verified.

HCL Building Blocks
-------------------

Terraform files commonly use ``.tf`` and ``.tfvars`` extensions. The root
module is the set of configuration files in the working directory. This
example shows variables, a provider, one resource, and an output:

.. code-block:: hcl

   terraform {
     required_providers {
       aws = {
         source = "hashicorp/aws"
       }
     }
   }

   variable "region" {
     description = "Cloud region for the example resource"
     type        = string
   }

   variable "instance_type" {
     description = "VM size supported in the selected region"
     type        = string
   }

   variable "ami_id" {
     description = "Image identifier valid in the selected region"
     type        = string
   }

   provider "aws" {
     region = var.region
   }

   resource "aws_instance" "example" {
     ami           = var.ami_id
     instance_type = var.instance_type

     tags = {
       Name        = "devops-lab"
       Environment = "lab"
     }
   }

   output "instance_id" {
     value = aws_instance.example.id
   }

The example needs an AWS provider declaration and credentials supplied by a
supported external method such as an AWS profile or workload identity. The
AMI must be valid in the selected region. It does not configure a secure
network, SSH access, or a production-ready VM. Add only the network rules the
workload requires and avoid hard-coded credentials. In a maintained project,
add a reviewed provider version constraint and commit the generated
``.terraform.lock.hcl`` file so collaborators resolve the same provider build.

Set input values in an uncommitted local file or an approved pipeline
configuration:

.. code-block:: hcl

   region        = "REGION"
   instance_type = "INSTANCE_TYPE"
   ami_id        = "AMI_ID_FOR_REGION"

Initialize and review the plan before applying:

.. code-block:: bash

   terraform init
   terraform fmt -check
   terraform validate
   terraform plan

State and Environments
----------------------

Terraform state records which remote objects correspond to resource
addresses in configuration. Treat the state file and saved plans as
sensitive: they can contain infrastructure details and secret values. Keep
state in an access-controlled backend that supports locking and versioned
recovery; do not commit state, crash logs, or saved plan files to a public
repository.

Choose environment separation deliberately. Separate root directories or
repositories make code and state boundaries visible. Workspaces create
multiple state instances from one configuration in a backend; they are useful
for similar deployments, but are not by themselves a security boundary or a
substitute for separate credentials and policy.

Modules, Provisioners, and Container Resources
-----------------------------------------------

A module is a reusable collection of resources, variables, and outputs.
Create one when a repeated infrastructure pattern needs a stable interface.
Pin registry module versions where supported, review module source and
permissions, and avoid abstractions that hide important network or access
decisions.

Provisioners execute commands on a local or remote machine during resource
creation or destruction. They are an escape hatch because Terraform cannot
reliably model all of the side effects they produce. Prefer native provider
resources, cloud-init, image building, or configuration management with
Ansible for host configuration.

Terraform can manage container or Kubernetes resources through providers.
Use it when that state has a clear owner. Do not have Terraform and a GitOps
controller both reconcile the same object. For a cluster and its workload
platform, a separate infrastructure apply followed by a workload delivery
pipeline often gives clearer credentials, dependencies, and rollback scope.

Test and Review Infrastructure
-------------------------------

Use the built-in checks in each change:

.. code-block:: bash

   terraform fmt -check -recursive
   terraform validate
   terraform plan -out=reviewed.tfplan

Review the plan as a change document. Confirm resource creation, deletion,
replacement, regions, public exposure, identity permissions, cost, and data
retention. Run ``terraform show reviewed.tfplan`` only in a secure environment;
the plan can contain sensitive values. Use ``terraform test`` for module
tests where the configuration includes tests and a compatible Terraform
version. Add policy checks and static analysis for the organization's
required security rules.

Useful checks include provider validation, plan review, module unit tests,
policy-as-code, and security scanning. No static tool can prove that an
infrastructure change is safe for every workload; include a controlled apply
and post-deployment verification where risk requires it.

Alternatives and Related Tools
------------------------------

Terraform is not the only IaC option. OpenTofu is an open-source Terraform
fork; Pulumi offers general-purpose language workflows; cloud-native tools
include AWS CloudFormation and Azure Bicep. Compare license, provider and
module ecosystem, state management, policy integration, team skills, and
migration cost before choosing. Syntax or state compatibility should not be
assumed across tools.

Related Topics
--------------

* :doc:`Provider-neutral Cloud Fundamentals <cloud/index>`
* :doc:`Microsoft Azure Fundamentals <cloud/azure>`
* :doc:`Kubernetes <kubernetes/index>`
* :doc:`Ansible Configuration Management <ansible>`
* :doc:`CI/CD and GitOps <delivery/index>`
* :doc:`DevSecOps and Software Supply Chain Security <security>`

References
----------

* `Terraform language documentation <https://developer.hashicorp.com/terraform/language>`__
* `Terraform core workflow <https://developer.hashicorp.com/terraform/intro/core-workflow>`__
* `Terraform state guidance <https://developer.hashicorp.com/terraform/language/state>`__
* `Terraform modules <https://developer.hashicorp.com/terraform/language/modules>`__
* `AWS provider documentation <https://registry.terraform.io/providers/hashicorp/aws/latest/docs>`__
