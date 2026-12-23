"""Permission profiles and human-approval checkpoints."""

from __future__ import annotations

from enum import StrEnum

from pydantic import BaseModel, Field


class PermissionScope(StrEnum):
    """Granular permission scopes for agents and skills."""

    READ_LOCAL_DATA = "read_local_data"
    WRITE_WORKSPACE = "write_workspace"
    EXECUTE_SANDBOX = "execute_sandbox"
    QUERY_APPROVED_LITERATURE = "query_approved_literature"
    NETWORK_EXTERNAL = "network_external"
    INSTALL_PACKAGE = "install_package"
    UPLOAD_DATA = "upload_data"
    PUBLISH_RESEARCH = "publish_research"
    LAB_EQUIPMENT = "lab_equipment"
    PHYSICAL_EXPERIMENT = "physical_experiment"


HUMAN_APPROVAL_REQUIRED: frozenset[PermissionScope] = frozenset(
    {
        PermissionScope.NETWORK_EXTERNAL,
        PermissionScope.INSTALL_PACKAGE,
        PermissionScope.UPLOAD_DATA,
        PermissionScope.PUBLISH_RESEARCH,
        PermissionScope.LAB_EQUIPMENT,
        PermissionScope.PHYSICAL_EXPERIMENT,
    }
)

AUTONOMOUS_FORBIDDEN: frozenset[PermissionScope] = frozenset(
    {
        PermissionScope.LAB_EQUIPMENT,
        PermissionScope.PHYSICAL_EXPERIMENT,
    }
)


class PermissionProfile(BaseModel):
    """Permission profile assigned to an agent or skill."""

    allowed: list[PermissionScope] = Field(
        default_factory=lambda: [
            PermissionScope.READ_LOCAL_DATA,
            PermissionScope.WRITE_WORKSPACE,
            PermissionScope.EXECUTE_SANDBOX,
        ]
    )
    require_human_approval: list[PermissionScope] = Field(
        default_factory=lambda: list(HUMAN_APPROVAL_REQUIRED)
    )


class PermissionDecision(BaseModel):
    """Result of evaluating an action against a permission profile."""

    allowed: bool
    requires_human_approval: bool = False
    reason: str = ""


def check_permission(
    profile: PermissionProfile,
    requested: PermissionScope,
    human_approved: bool = False,
) -> PermissionDecision:
    """Enforce permission boundaries and human-in-the-loop checkpoints."""
    if requested in AUTONOMOUS_FORBIDDEN and not human_approved:
        return PermissionDecision(
            allowed=False,
            requires_human_approval=True,
            reason=(
                f"Scope '{requested.value}' is forbidden for autonomous execution "
                "and requires explicit human approval."
            ),
        )

    if requested in HUMAN_APPROVAL_REQUIRED and not human_approved:
        return PermissionDecision(
            allowed=False,
            requires_human_approval=True,
            reason=f"Scope '{requested.value}' requires explicit human approval.",
        )

    if requested not in profile.allowed and not human_approved:
        return PermissionDecision(
            allowed=False,
            requires_human_approval=False,
            reason=f"Scope '{requested.value}' is not granted in this permission profile.",
        )

    return PermissionDecision(allowed=True, requires_human_approval=False, reason="Permitted")
