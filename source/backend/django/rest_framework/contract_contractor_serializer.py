from django.db.models import Sum
from rest_framework import serializers

from ..models import ContractContractor  # Adapt this import to the project layout.


class ContractContractorSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContractContractor
        fields = ("id", "contract", "contractor", "share", "contractor_type")

    def validate(self, attrs):
        instance = self.instance
        contract = attrs.get("contract", getattr(instance, "contract", None))
        share = attrs.get("share", getattr(instance, "share", None))
        if contract is None or share is None:
            return attrs  # Required-field validation handles missing create data.
        if not 0 <= share <= 100:
            raise serializers.ValidationError({"share": "Share must be between 0 and 100."})

        others = ContractContractor.objects.filter(contract=contract)
        if instance is not None:
            others = others.exclude(pk=instance.pk)
        total_share = others.aggregate(total=Sum("share"))["total"] or 0
        if total_share + share > 100:
            raise serializers.ValidationError(
                {"share": "শেয়ার এর মোট পরিমাণ ১০০ এর বেশি হতে পারবে না"}
            )
        return attrs
