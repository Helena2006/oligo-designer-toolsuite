############################################
# imports
############################################

from oligo_designer_toolsuite.oligo_property_filter import BasePropertyFilter
# TODO

############################################
# Model Filter Classes
############################################


class ModelPropertyFilter(BasePropertyFilter):
    """
    TODO: Explanation
    """

    def __init__(
        self,
        model_id: str,
        threshold: float, # zum Vergleichen
        # TODO
    ) -> None:
        """Constructor for the ModelPropertyFilter class."""
        super().__init__() # ruft constructor von BasePropertyFilter auf
        self.model_id = model_id
        self.threshold = threshold
        
    def apply(self, sequence: str) -> bool:
        """
        TODO: Explanation
        """
        # Aufruf der Modelle
        # wenn model_id ubk, dann Fehler

