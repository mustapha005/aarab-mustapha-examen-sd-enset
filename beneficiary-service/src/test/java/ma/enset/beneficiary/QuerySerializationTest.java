package ma.enset.beneficiary;

import com.fasterxml.jackson.databind.ObjectMapper;
import ma.enset.api.*;
import org.axonframework.messaging.responsetypes.ResponseTypes;
import org.axonframework.serialization.json.JacksonSerializer;
import org.junit.jupiter.api.Test;
import java.math.BigDecimal;
import java.time.Instant;
import static org.assertj.core.api.Assertions.assertThat;

/** A regression for the real Axon Server boundary, which an in-process query bus does not exercise. */
class QuerySerializationTest {
    final JacksonSerializer serializer = JacksonSerializer.builder().objectMapper(new ObjectMapper().findAndRegisterModules()).build();

    @Test void beneficiaryCollectionRetainsItsItemTypeAfterWireRoundTrip() {
        var beneficiary = new BeneficiaryView("b1", "Aarab", "Mustapha", "011780000000000000000125", PersonType.PHYSICAL);
        Object restored = serializer.deserialize(serializer.serialize(new BeneficiaryView[]{beneficiary}, byte[].class));
        assertThat(ResponseTypes.multipleInstancesOf(BeneficiaryView.class).convert(restored)).containsExactly(beneficiary);
    }
    @Test void transferCollectionRetainsMoneyDateAndEnumsAfterWireRoundTrip() {
        var transfer = new TransferView("t1", "b1", "011780000000000000000125", new BigDecimal("250.00"), "Test", Instant.parse("2026-12-07T09:00:00Z"), TransferType.INSTANT, TransferStatus.PENDING);
        Object restored = serializer.deserialize(serializer.serialize(new TransferView[]{transfer}, byte[].class));
        assertThat(ResponseTypes.multipleInstancesOf(TransferView.class).convert(restored)).containsExactly(transfer);
    }
}
