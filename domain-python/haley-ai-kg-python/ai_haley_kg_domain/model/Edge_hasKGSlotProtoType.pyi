
import datetime
from ai_haley_kg_domain.model.Edge_hasKGEdge import Edge_hasKGEdge


class Edge_hasKGSlotProtoType(Edge_hasKGEdge):
        kGAllowedEntityTypes: str
        kGAllowedValueTaxonomy: str
        kGAllowedValues: str
        kGMaxCardinality: int
        kGMinCardinality: int
        kGParticipationType: str
        kGSlotRoleSequence: int
        kGSlotRoleType: str
        kGSlotTypeExternIdentifier: str

