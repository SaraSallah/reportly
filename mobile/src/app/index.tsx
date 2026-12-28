import { ActivityIndicator, FlatList, StyleSheet, View } from "react-native";
import { SafeAreaView } from "react-native-safe-area-context";

import CustomButton from "@/components/CustomButton";
import { ThemedText } from "@/components/themed-text";
import { ThemedView } from "@/components/themed-view";
import { Spacing } from "@/constants/theme";
import { useTheme } from "@/hooks/use-theme";
import { useTodayReport } from "@/hooks/use-today-report";

const TOP_CURRENCIES = [
  "EGP","EUR", "GBP", "JPY", "CHF", "CAD", "CNY", "SAR", "AED", "KWD",
];

const STATUS_MESSAGES = {
  idle: "Generate or open today's report.",
  loading: "Loading today's report...",
  pending: "Generating your report...",
  not_found: "No report has been generated today.",
  completed: "Your report is ready!",
};

export default function HomeScreen() {
  const theme = useTheme();
  const { state, isBusy, generate, load } = useTodayReport();
  const report = state.status === "completed" ? state.report : null;
  const rates = report?.rates ?? {};

  return (
    <SafeAreaView style={[styles.screen, { backgroundColor: theme.background }]}>
      <View>
        <ThemedText type="subtitle">Reportly</ThemedText>
        <ThemedText themeColor="textSecondary">Your daily financial overview</ThemedText>
      </View>

      <ThemedView type="backgroundElement" style={styles.card}>
        {isBusy && <ActivityIndicator />}
        <ThemedText style={styles.message}>
          {state.status === "failed" ? state.message : STATUS_MESSAGES[state.status]}
        </ThemedText>
      </ThemedView>

      <View style={styles.buttons}>
        <CustomButton
          testID="generate-report"
          title="Generate"
          disabled={isBusy}
          onPress={generate}
        />
        <CustomButton
          testID="load-report"
          title="Today's report"
          variant="secondary"
          disabled={isBusy}
          onPress={load}
        />
      </View>

      {report && (
        <FlatList
          data={TOP_CURRENCIES.filter((code) => code in rates)}
          keyExtractor={(code) => code}
          showsVerticalScrollIndicator={false}
          ListHeaderComponent={
            <ThemedText type="smallBold" themeColor="textSecondary">
              1 {report.currency} on {report.day}
            </ThemedText>
          }
          renderItem={({ item: code }) => (
            <View style={[styles.row, { borderBottomColor: theme.backgroundSelected }]}>
              <ThemedText>{code}</ThemedText>
              <ThemedText>
                {rates[code].toLocaleString(undefined, { maximumFractionDigits: 4 })}
              </ThemedText>
            </View>
          )}
        />
      )}
    </SafeAreaView>
  );
}

const styles = StyleSheet.create({
  screen: {
    flex: 1,
    gap: Spacing.three,
    paddingHorizontal: Spacing.four,
    paddingTop: Spacing.three,
  },
  card: {
    flexDirection: "row",
    alignItems: "center",
    gap: Spacing.two,
    padding: Spacing.three,
    borderRadius: 16,
  },
  message: {
    flexShrink: 1,
  },
  buttons: {
    flexDirection: "row",
    gap: Spacing.two,
  },
  row: {
    flexDirection: "row",
    justifyContent: "space-between",
    paddingVertical: 12,
    borderBottomWidth: StyleSheet.hairlineWidth,
  },
});
